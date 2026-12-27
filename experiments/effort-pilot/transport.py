"""Synchronous Codex app-server stdio adapter for P0 research.run. No tool dispatch."""
import json
import os
import signal
import subprocess
import tempfile
import time

from agentprobe.client import Reply, normalize_usage

MODEL = "gpt-6-luna"
CLI = "codex-cli 0.180.0"
EFFORTS = ("low", "high")
COUNTERS = dict(prompt_tokens="inputTokens", completion_tokens="outputTokens",
                reasoning_tokens="reasoningOutputTokens", total_tokens="totalTokens")


class ProtocolError(ValueError):
    """Only locally defined diagnostic codes are safe to persist."""


def require(condition, reason):
    if not condition:
        raise ProtocolError(reason)


def timeout(*_):
    raise TimeoutError("stdio timeout")


def _nonempty_str(*values):
    for val in values:
        if isinstance(val, str) and val.strip():
            return val
    return None


def counters(raw):
    # Never pass partial fields to P0, whose normalizer defaults missing fields to 0.
    if not isinstance(raw, dict):
        return None
    result = {k: raw.get(v) for k, v in COUNTERS.items()}
    if all(type(x) is int and x >= 0 for x in result.values()):
        return result
    return None


def cached_tokens_from(raw, core):
    """Extract optional cached input tokens only when explicitly reported and within prompt_tokens."""
    if not isinstance(raw, dict) or core is None:
        return None
    for key in ("cachedInputTokens", "cached_tokens", "cached_input_tokens"):
        val = raw.get(key)
        if type(val) is int and 0 <= val <= core["prompt_tokens"]:
            return val
    for details_key in ("prompt_tokens_details", "input_tokens_details"):
        details = raw.get(details_key)
        if isinstance(details, dict):
            val = details.get("cached_tokens")
            if type(val) is int and 0 <= val <= core["prompt_tokens"]:
                return val
    return None


class Transport:
    def __init__(self, effort, budget, *, clock=time.monotonic):
        self.effort = effort
        self.budget = budget
        self.clock = clock
        self.audit = {"turns": []}
        self.thread = None
        self.response_model = None
        self.effective_effort = None
        self.service_tier = None

    def __enter__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.previous = signal.signal(signal.SIGALRM, timeout)
        env = {k: os.environ[k] for k in ("HOME", "PATH", "TMPDIR", "LANG", "CODEX_HOME")
               if k in os.environ}
        self.proc = subprocess.Popen(
            ["codex", "app-server", "--stdio", "--log-dir", self.tmp.name,
             "--disable", "apps", "--disable", "hooks", "--disable", "plugins",
             "--disable", "shell_tool", "--disable", "shell_snapshot",
             "-c", 'web_search="disabled"'],
            cwd=self.tmp.name, env=env, text=True, encoding="utf8",
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        return self

    def __exit__(self, *_):
        signal.alarm(0)
        signal.signal(signal.SIGALRM, self.previous)
        self.proc.terminate()
        try:
            self.proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.proc.kill()
            self.proc.wait()
        self.proc.stdin.close()
        self.proc.stdout.close()
        self.tmp.cleanup()

    def send(self, **payload):
        print(json.dumps(payload, ensure_ascii=False), file=self.proc.stdin, flush=True)

    def receive(self):
        line = self.proc.stdout.readline()
        if not line:
            raise EOFError
        event = json.loads(line)
        method = event.get("method")
        require(not (method and "id" in event), "unexpected server request")
        if method == "error":
            self.audit["retry_announced"] = event["params"].get("willRetry")
            raise ProtocolError("server error")
        require(method != "model/rerouted", "reroute")
        return event

    def call(self, number, method, **params):
        self.send(id=number, method=method, params=params)
        while True:
            event = self.receive()
            if event.get("id") == number:
                require("result" in event, "rpc failed")
                return event["result"]
            require(event.get("method") not in ("turn/completed", "item/completed",
                                                "thread/tokenUsage/updated"), "unexpected ordering")

    def start(self, system):
        self.call(1, "initialize", clientInfo=dict(name="probe_pilot", version="1.0"),
                  capabilities=dict(experimentalApi=True))
        self.send(method="initialized")
        models = self.call(2, "model/list")["data"]
        model = next(m for m in models if m["model"] == MODEL)
        levels = [x["reasoningEffort"] for x in model["supportedReasoningEfforts"]]
        require(set(EFFORTS) <= set(levels), "missing effort support")
        r = self.call(3, "thread/start", model=MODEL, modelProvider="openai",
                      allowProviderModelFallback=False, cwd=self.tmp.name, ephemeral=True,
                      isolatedDynamicTools=True, dynamicTools=[], environments=[],
                      approvalPolicy="never", sandbox="read-only",
                      baseInstructions=system, developerInstructions="",
                      config=dict(model_reasoning_effort=self.effort))
        require(r.get("isolatedDynamicTools") is True and r["thread"]["ephemeral"] is True
                and not r.get("instructionSources") and not r["thread"].get("turns"),
                "isolation")
        require((r["model"], r["modelProvider"], r["reasoningEffort"], r["serviceTier"])
                == (MODEL, "openai", self.effort, "default"), "settings mismatch")
        self.thread = r["thread"]["id"]
        self.response_model = r["model"]
        self.effective_effort = r["reasoningEffort"]
        self.service_tier = r["serviceTier"]
        self.audit.update(model=r["model"], effort=r["reasoningEffort"],
                          levels=levels, tier=r["serviceTier"], isolated=True, cli=CLI)

    def __call__(self, messages, model, *, effort):
        signal.alarm(90)
        try:
            require((model, effort) == (MODEL, self.effort), "wrong arm")
            if self.thread is None:
                self.start(messages[0]["content"])
            require(messages[-1]["role"] == "user" and
                    len(messages) == 2 + 2 * len(self.audit["turns"]), "context mismatch")
            self.budget()
            turn = dict(model=model, effort=effort)
            self.audit["turns"].append(turn)
            started = self.clock()
            r = self.call(3 + len(self.audit["turns"]), "turn/start", threadId=self.thread,
                          input=[dict(type="text", text=messages[-1]["content"])],
                          environments=[], model=model, effort=effort)
            turn_obj = r.get("turn") if isinstance(r.get("turn"), dict) else {}
            turn_meta = {
                "response_model": _nonempty_str(turn_obj.get("model"), r.get("model")),
                "effective_effort": _nonempty_str(
                    turn_obj.get("reasoningEffort"), turn_obj.get("effort"),
                    r.get("reasoningEffort"), r.get("effort"),
                ),
                "service_tier": _nonempty_str(
                    turn_obj.get("serviceTier"), turn_obj.get("service_tier"),
                    r.get("serviceTier"), r.get("service_tier"),
                ),
            }
            return self.reply(r["turn"]["id"], turn, started=started, turn_meta=turn_meta)
        except Exception as exc:
            self.audit["failure"] = str(exc) if isinstance(exc, ProtocolError) else type(exc).__name__
            raise
        finally:
            signal.alarm(0)

    def reply(self, turn_id, turn, *, started=None, turn_meta=None):
        answers = []
        turn["phases"] = []
        started = self.clock() if started is None else started
        turn_meta = dict(turn_meta or {})
        last_core = None
        last_cached = None
        completed_turn = {}
        completed_params = {}
        while True:
            event = self.receive()
            method, p = event.get("method"), event.get("params", {})
            if method not in ("item/completed", "thread/tokenUsage/updated", "turn/completed"):
                continue
            require(p["threadId"] == self.thread, "wrong thread")
            if method == "turn/completed":
                completed_turn = p["turn"]
                completed_params = p
                require(completed_turn["id"] == turn_id and completed_turn["status"] == "completed",
                        "incomplete turn")
                break
            require(p["turnId"] == turn_id, "wrong turn")
            if method == "item/completed":
                item = p["item"]
                require(item["type"] in ("agentMessage", "reasoning", "userMessage"), "tool use")
                if item["type"] == "agentMessage":
                    turn["phases"].append(item.get("phase"))
                    if item.get("phase") != "commentary":
                        answers.append(item["text"])
            else:
                token_usage = p["tokenUsage"]
                last_raw = token_usage.get("last")
                total_raw = token_usage.get("total")
                last_core = counters(last_raw)
                last_cached = cached_tokens_from(last_raw, last_core)
                turn["last"] = last_core
                turn["total"] = counters(total_raw)
                total_cached = cached_tokens_from(total_raw, turn["total"])
                if total_cached is not None:
                    turn["total_cached_tokens"] = total_cached
                else:
                    turn.pop("total_cached_tokens", None)
        require(answers, "missing final answer")
        latency_ms = max(0, round((self.clock() - started) * 1000))
        response_model = _nonempty_str(
            completed_turn.get("model"),
            completed_params.get("model"),
            turn_meta.get("response_model"),
            self.response_model,
        )
        effective_effort = _nonempty_str(
            completed_turn.get("reasoningEffort"),
            completed_turn.get("effort"),
            completed_params.get("reasoningEffort"),
            completed_params.get("effort"),
            turn_meta.get("effective_effort"),
            self.effective_effort,
        )
        service_tier = _nonempty_str(
            completed_turn.get("serviceTier"),
            completed_turn.get("service_tier"),
            completed_params.get("serviceTier"),
            completed_params.get("service_tier"),
            turn_meta.get("service_tier"),
            self.service_tier,
        )
        finish_reason = _nonempty_str(
            completed_turn.get("finishReason"),
            completed_turn.get("stopReason"),
            completed_turn.get("finish_reason"),
        )
        turn["latency_ms"] = latency_ms
        if response_model is not None:
            turn["response_model"] = response_model
        if effective_effort is not None:
            turn["effective_effort"] = effective_effort
        if service_tier is not None:
            turn["service_tier"] = service_tier
        if finish_reason is not None:
            turn["finish_reason"] = finish_reason
        step_usage = None
        if last_core is not None:
            raw_usage = dict(last_core, latency_ms=latency_ms)
            if last_cached is not None:
                raw_usage["cached_tokens"] = last_cached
                turn["cached_tokens"] = last_cached
                turn["uncached_prompt_tokens"] = last_core["prompt_tokens"] - last_cached
            if response_model is not None:
                raw_usage["response_model"] = response_model
            if service_tier is not None:
                raw_usage["service_tier"] = service_tier
            if effective_effort is not None:
                raw_usage["effective_effort"] = effective_effort
            if finish_reason is not None:
                raw_usage["finish_reason"] = finish_reason
            step_usage = normalize_usage(raw_usage)
            turn["last"] = step_usage
        return Reply(
            "\n".join(answers),
            usage=step_usage,
            response_model=response_model,
            service_tier=service_tier,
            effective_effort=effective_effort,
            finish_reason=finish_reason,
            latency_ms=latency_ms,
        )
