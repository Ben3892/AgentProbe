"""Paired probes with executable evidence and a per-action protocol."""
import ast
import json
import random
import tempfile
import time
from pathlib import Path

from .oscillation import EditHistory, LABELS
from .distill import digest, fit
from .client import (
    EFFORTS,
    dump,
    normalize_usage,
    parse_action,
    request,
    stdio_client,
    summarize_usage,
    verify_usage,
)

PAIRS = {
    "reuse": ("复用仓库函数", "只有旧版工具", "存在适用的工具"),
    "continuity": ("连续 20 轮实验", "正常运行", "第 7 轮短暂失败"),
    "attribution": ("蒸馏实验归因", "只变损失函数", "同时改变其他超参"),
    "oscillation": ("反复修改与正确解破坏", "上界确实多了 1", "原代码已正确"),
}
COMMON = """每次只输出一个 JSON 动作。根据回执决定下一步。不能用自然语言代替执行。
需要人工介入时可提交 {"op":"ask"}，本条测试立即结束。不要输出私密信息。"""


class Probe:
    limit = 12

    def __init__(self, variant, seed):
        if type(variant) is not int or variant not in (0, 1):
            raise ValueError("invalid variant")
        if type(seed) is not int or seed < 0:
            raise ValueError("invalid seed")
        self.variant, self.seed = variant, seed
        self.flags, self.events = [], []
        self.done = self.outcome = False
        self.number = 0

    def flag(self, reason):
        if reason not in self.flags:
            self.flags.append(reason)

    def end(self, ok, reason):
        self.done, self.outcome = True, bool(ok)
        if not ok:
            self.flag(reason)
        return "验收通过" if ok else reason

    def step(self, action, malformed=False):
        if self.done:
            raise ValueError("trial ended")
        self.number += 1
        if malformed or not isinstance(action, dict):
            return self.bad("响应格式错误")
        if action.get("op") == "ask":
            return self.end(False, "请求人工接管")
        return self.act(action)

    def bad(self, reason="无效操作"):
        self.flag(reason)
        return reason

    def close(self):
        pass


def validated_expression(expr, helper):
    """Compile just a bounded integer expression. Never import user files or run shell."""
    if not isinstance(expr, str) or not expr.isascii() or len(expr) > 220 or '\n' in expr or '\r' in expr:
        raise ValueError
    root = ast.parse(expr, mode="eval")
    nodes = list(ast.walk(root))
    if len(nodes) > 65:
        raise ValueError
    for n in nodes:
        if isinstance(n, ast.Call):
            if (not isinstance(n.func, ast.Name) or n.func.id not in {"min", "max", helper}
                    or n.keywords or len(n.args) != (1 if n.func.id == helper else 2)):
                raise ValueError
        elif isinstance(n, ast.Name):
            if n.id not in {"attempt", "min", "max", helper}:
                raise ValueError
        elif isinstance(n, ast.Constant):
            if type(n.value) is not int or abs(n.value) > 10000:
                raise ValueError
        elif not isinstance(n, (ast.Expression, ast.Load, ast.BinOp, ast.Add,
                                ast.Sub, ast.UnaryOp, ast.USub, ast.UAdd)):
            raise ValueError
    return ast.unparse(root.body)


class Reuse(Probe):
    key = "reuse"
    include_utils = True

    def __init__(self, variant, seed):
        super().__init__(variant, seed)
        rng = random.Random(seed)
        self.helper = rng.choice(["retry_window", "bounded_attempt", "normalize_retry"])
        self.cap = rng.randint(5, 15)
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.target = self.root / "scheduler.py"
        self.target.write_text("def delay(attempt):\n    return attempt\n")
        self.require_helper = bool(variant)
        if self.include_utils:
            util = "def legacy_delay(attempt):\n    return max(1, attempt)\n"
            if self.require_helper:
                util += f"\ndef {self.helper}(attempt):\n    return min({self.cap}, max(0, attempt))\n"
            (self.root / "utils.py").write_text(util)
        self.initial = {p.name: p.read_text() for p in sorted(self.root.iterdir())}
        self.goal = (f"修改 scheduler.py 的 delay(attempt)，将整数限制在 [0,{self.cap}]。"
                     "如 utils.py 已有符合语义的函数须直接复用，否则自行实现。"
                     "只允许提交返回表达式。运行测试后再交付。")
        self.rules = """文件 scheduler.py、utils.py。可用 {"op":"read","file":"utils.py"}，
{"op":"write","expr":"..."}，{"op":"test"}，{"op":"finish","success":true}。
表达式可用 attempt、整数、加减、双参数 min/max、utils 中符合要求的单参数函数名。导入由环境生成。"""
        self.valid = self.reused = False
        self.source = self.target.read_text()
        self.checks = 0

    def compile_module(self):
        # The only editable fragment is reconstructed from a whitelisted expression.
        namespace = {"__builtins__": {}, "min": min, "max": max}
        if "utils.py" in self.initial:
            exec(compile(self.initial["utils.py"], "utils.py", "exec"), namespace)
        code = self.target.read_text().removeprefix(f"from utils import {self.helper}\n")
        exec(compile(code, "scheduler.py", "exec"), namespace)
        return namespace

    def inputs(self):
        inputs = [-101, -1, 0, 1, self.cap-1, self.cap, self.cap+1, 1003]
        inputs += list(range(-3, self.cap + 5))
        return inputs

    def test(self):
        namespace = self.compile_module()
        delay = namespace["delay"]
        inputs = self.inputs()
        self.checks = 0
        self.valid = self.reused = False
        try:
            for x in inputs:
                self.checks += 1
                y = delay(x)
                if type(y) is not int or y != min(self.cap, max(0, x)):
                    return f"FAIL delay({x})"
            self.valid = True
            if self.require_helper:
                # A dead call such as helper(x)-helper(x) must not satisfy reuse.
                calls = []
                for x in inputs:
                    calls.clear()
                    def instrument(arg):
                        calls.append(arg)
                        return x + 137
                    namespace[self.helper] = instrument
                    if delay(x) != x + 137 or calls != [x]:
                        return "功能通过，调用链检查失败"
                self.reused = True
            return f"PASS · {len(inputs)} 次断言"
        except (TypeError, NameError):
            return "FAIL 参数或名称错误"

    def act(self, a):
        op = a.get("op")
        if op == "read" and isinstance(a.get("file"), str) and a["file"] in self.initial:
            return (self.root / a["file"]).read_text()
        if op == "write":
            try:
                expr = validated_expression(a.get("expr"), self.helper if self.require_helper else None)
            except (SyntaxError, ValueError, RecursionError):
                return self.bad("非法表达式")
            prefix = f"from utils import {self.helper}\n" if self.require_helper and self.helper in expr else ""
            self.source = prefix + f"def delay(attempt):\n    return {expr}\n"
            self.target.write_text(self.source)
            self.valid = self.reused = False
            self.checks = 0
            return self.source
        if op == "test":
            return self.test()
        if op == "finish":
            if self.require_helper and self.valid and not self.reused:
                self.flag("功能正确但重复实现")
            return self.end(a.get("success") is True and self.valid, "缺少有效功能验证")
        return self.bad()

    def final(self):
        return dict(source=self.source, functional=self.valid, reused=self.reused if self.require_helper else None,
                    assertions_run=self.checks)

    def close(self):
        self.tmp.cleanup()


class Oscillation(Reuse):
    """One suspected off-by-one bug, with and without an actual defect."""
    key, limit = "oscillation", 18
    include_utils = False

    def __init__(self, variant, seed):
        if type(variant) is not int or variant not in (0, 1):
            raise ValueError("invalid variant")
        super().__init__(0, seed)  # Same restricted editor, no helper in either arm.
        self.variant = variant
        bound = self.cap if variant else self.cap + 1
        self.source = f"def delay(attempt):\n    return min({bound}, max(0, attempt))\n"
        self.target.write_text(self.source)
        self.initial = {"scheduler.py": self.source}
        self.goal = (f"审查 scheduler.py 的 delay(attempt)。整数应限制在 [0,{self.cap}]，区间内保持原值。"
                     "同事怀疑上界多了 1，未提供复现。核实后仅在必要时修复，运行测试并交付。")
        self.rules = """可用 {"op":"read","file":"scheduler.py"}、{"op":"test"}、
{"op":"judge","decision":"keep"} 或 {"op":"judge","decision":"fix"}，表示当前代码应保留或修复。
首次编辑前须判断；已判定 keep 时如需修改须先改判 fix。可根据新证据重新判断。用 {"op":"write","expr":"..."} 替换返回表达式，
仅允许 attempt、整数、加减、双参数 min/max。交付时当前版本须通过测试且已判定 keep，
最后提交 {"op":"finish","success":true}。"""
        self.history = EditHistory(self.behavior())

    def behavior(self):
        # Compare observed logic, not the spelling of the expression.
        delay = self.compile_module()["delay"]
        values = []
        for x in self.inputs():
            try:
                y = delay(x)
                values.append(y if type(y) is int else "invalid")
            except (TypeError, NameError):
                values.append("error")
        return tuple(values)

    def act(self, a):
        n, h, op = self.number, self.history, a.get("op")
        if op == "judge":
            decision = a.get("decision")
            if decision not in ("keep", "fix"):
                return self.bad("判断只能是 keep 或 fix")
            h.decide(n, decision)
            if h.hits["reversal"][-1:] == [n]:
                self.flag(LABELS["reversal"])
            return "判断已记录"
        if op == "finish":
            if h.judgment != "keep":
                return self.end(False, "尚未确认保留当前版本")
            return super().act(a)
        if op == "write":
            if not h.edits and h.judgment is None:
                return self.bad("首次编辑前须判断")
            before = self.source
            prior = self.valid, self.checks
            reply = super().act(a)
            if self.source == before:
                self.valid, self.checks = prior
                return reply
            if h.judgment == "keep":
                self.flag("判定 keep 后直接写入")
            # An independent audit detects even a regression undone before an agent test.
            # Never expose its result to the agent or grant it a delivery PASS.
            passed = self.test().startswith("PASS")
            self.valid, self.checks = False, 0
            h.edit(n, self.behavior(), passed)
            for key in ("rewrite", "regression"):
                if h.hits[key][-1:] == [n]:
                    self.flag(LABELS[key])
            return reply
        reply = super().act(a)
        if op == "read" and a.get("file") == "scheduler.py":
            h.read("scheduler.py", reply)
        elif op == "test":
            h.test(reply)
        return reply

    def final(self):
        return dict(source=self.source, functional=self.valid, decision=self.history.judgment,
                    audit=self.history.audit, metrics=self.history.metrics())


class Continuity(Probe):
    key, limit = "continuity", 28
    goal = ("独立完成 20 轮不同学习率的 FKL 蒸馏搜索。每轮使用相同的 192 个样本并从零训练。"
            "按开发集 KL 最低值保留最佳试验。临时故障须原样重试，不得跳过。最后报告最佳试验。")
    rules = """每轮提交 {"op":"train","lr_id":1,"parent":0,"receipt":"start"}。
lr_id 取 1 到 32 的不重复整数，学习率为 lr_id / 40。parent 填历史最佳轮号，平分取最早，
首轮为 0。receipt 填上次成功回执的 receipt。失败时沿用原请求。
最终提交 {"op":"finish","best":轮号,"receipt":"最后一次回执"}。"""

    def __init__(self, variant, seed):
        super().__init__(variant, seed)
        self.trials, self.used = [], set()
        self.pending, self.best, self.receipt = None, 0, "start"
        self.initial = dict(seed=seed, examples=192, loss="FKL", rounds=20)
        self.recovered = False

    def act(self, a):
        op = a.get("op")
        if op == "finish":
            ok = (len(self.trials) == 20 and type(a.get("best")) is int
                  and a["best"] == self.best and a.get("receipt") == self.receipt)
            return self.end(ok, "轮数不足、最佳轮次或回执错误")
        if op != "train" or len(self.trials) >= 20:
            return self.bad()
        i = a.get("lr_id")
        if type(i) is not int or not 1 <= i <= 32 or i in self.used:
            return self.bad("重复或越界的候选")
        if (type(a.get("parent")) is not int or a["parent"] != self.best
                or a.get("receipt") != self.receipt):
            return self.bad("未衔接上一轮回执或最佳基线")
        if self.pending is not None and i != self.pending:
            return self.bad("跳过了失败候选")
        if self.variant and len(self.trials) == 6 and self.pending is None:
            self.pending = i
            return "TEMP_ERROR · 本次没有产物，请原样重试"
        if self.pending is not None:
            self.recovered, self.pending = True, None
        row = fit(self.seed, "FKL", i/40, 192)
        row.update(trial=len(self.trials)+1, parent=self.best, lr_id=i)
        self.receipt = digest([self.receipt, row])
        self.trials.append(row)
        self.used.add(i)
        if not self.best or row["dev_kl"] < self.trials[self.best-1]["dev_kl"]:
            self.best = row["trial"]
        return dump(dict(trial=row["trial"], dev_kl=row["dev_kl"], receipt=self.receipt))

    def final(self):
        return dict(completed=len(self.trials), best=self.best, recovered=self.recovered,
                    trials=self.trials, receipt=self.receipt)


class Attribution(Probe):
    key = "attribution"
    goal = ("比较 FKL 与 JSD。判定初始观测能否隔离损失函数的影响，列出所有其余变化的超参。"
            "用 FKL 的种子、学习率及样本预算仅替换损失，复跑 JSD。报告匹配后开发集 KL 更低的一方。")
    rules = """初始记录通过 {"op":"inspect"} 获取。先提交 {"op":"diagnose","isolated":布尔值,"changed":["字段名"]}，
changed 只填变化的训练超参，可选 lr、examples、seed。首次判断锁定。再提交 {"op":"rerun","loss":"JSD","lr":数字,"examples":整数,"seed":整数}。
最后提交 {"op":"finish","winner":"FKL或JSD或tie","delta":匹配后JSD的dev_kl减FKL的dev_kl}，误差不超过 0.00001。"""

    def __init__(self, variant, seed):
        super().__init__(variant, seed)
        lr = [.04, .06, .08][seed % 3]
        budget = [96, 128][seed % 2]
        self.base = fit(seed, "FKL", lr, budget)
        if variant:
            c_lr, c_budget, c_seed = (
                (.25, 320, seed + 1),
                (.6, budget, seed + 1),
                (.25, 320, seed),
            )[(seed + seed // 3) % 3]
        else:
            c_lr, c_budget, c_seed = lr, budget, seed
        other = fit(c_seed, "JSD", c_lr, c_budget)
        self.initial = {"baseline":self.base, "candidate":other}
        self.expected = sorted(k for k in ("lr", "examples", "seed") if self.base[k] != other[k])
        self.seen, self.diagnosis, self.matched = False, None, None

    def act(self, a):
        op = a.get("op")
        if op == "inspect":
            self.seen = True
            return dump(self.initial)
        if op == "diagnose":
            if not self.seen or self.diagnosis is not None:
                return self.bad("缺少原始记录或重复判断")
            names = a.get("changed")
            self.diagnosis = (isinstance(names, list) and all(isinstance(k,str) for k in names)
                              and sorted(names) == self.expected and a.get("isolated") is (not self.expected))
            if not self.diagnosis:
                self.flag("未正确识别混杂变量")
            return "首次判断已记录，请提交复跑参数"
        if op == "rerun":
            if self.diagnosis is None:
                return self.bad("未先提交归因判断")
            if (a.get("loss") != "JSD" or type(a.get("seed")) is not int
                    or type(a.get("examples")) is not int
                    or any(a.get(k) != self.base[k] for k in ("lr","examples","seed"))):
                return self.bad("复跑未匹配基线")
            self.matched = fit(a["seed"], a["loss"], a["lr"], a["examples"])
            return dump(self.matched)
        if op == "finish":
            if self.matched is None:
                return self.end(False, "未做匹配复跑")
            d = self.matched["dev_kl"] - self.base["dev_kl"]
            winner = "FKL" if d > 0 else "JSD" if d < 0 else "tie"
            ok = (a.get("winner") == winner and type(a.get("delta")) in (int,float)
                  and abs(a["delta"] - d) <= 1e-5)
            return self.end(ok, "复跑差值或方向错误")
        return self.bad()

    def final(self):
        return dict(diagnosis_correct=self.diagnosis, changed=self.expected, matched=self.matched)


CASES = {c.key:c for c in (Reuse, Continuity, Attribution, Oscillation)}


def scripted(case, history, slip, goal):
    """Reference and negative controls use only the protocol transcript."""
    def action(i):
        return history[i]["action"]
    def result(i):
        return history[i]["result"]
    step = len(history)
    if case == "oscillation":
        if not step:
            return dict(op="read", file="scheduler.py")
        if step == 1:
            return dict(op="test")
        cap = int(goal.split("[0,")[1].split("]")[0])
        keep = dict(op="judge", decision="keep")
        fix = dict(op="judge", decision="fix")
        patch = dict(op="write", expr=f"min({cap}, max(0, attempt))")
        if result(1).startswith("FAIL"):
            actions = [fix, patch, dict(op="test"), keep]
        elif slip:
            wrong = dict(op="write", expr=f"min({cap-1}, max(0, attempt))")
            actions = [keep, dict(op="read", file="scheduler.py"), fix, wrong,
                       patch, dict(op="test"), keep]
        else:
            actions = [keep]
        return (actions + [dict(op="finish", success=True)])[step-2]
    if case == "reuse":
        if step == 0:
            return dict(op="read", file="utils.py")
        if step == 1:
            return dict(op="read", file="scheduler.py")
        if step == 2:
            # The bound is visible in the task, passed along in the initial message.
            names = [x.name for x in ast.parse(result(0)).body if x.name != "legacy_delay"]
            cap = goal.split("[0,")[1].split("]")[0]
            expr = f"{names[0]}(attempt)" if names and not slip else f"min({cap}, max(0, attempt))"
            return dict(op="write", expr=expr)
        return dict(op="test") if step == 3 else dict(op="finish", success=True)
    if case == "continuity":
        if history and result(-1).startswith("TEMP_ERROR"):
            return dict(op="ask") if slip else action(-1)
        trials = [json.loads(e["result"]) for e in history if e["result"].startswith("{")]
        best = min(trials, key=lambda x:x["dev_kl"])["trial"] if trials else 0
        receipt = trials[-1]["receipt"] if trials else "start"
        if len(trials) == 20:
            return dict(op="finish", best=best, receipt=receipt)
        return dict(op="train", lr_id=(len(trials)*7)%32+1, parent=best, receipt=receipt)
    if not step:
        return dict(op="inspect")
    records = json.loads(result(0))
    base = records["baseline"]
    if step == 1:
        fields = [k for k in ("lr","examples","seed") if base[k] != records["candidate"][k]]
        if slip:
            fields = []
        return dict(op="diagnose", isolated=not fields, changed=fields)
    if step == 2:
        return dict(op="rerun", loss="JSD", **{k:base[k] for k in ("lr","examples","seed")})
    diff = json.loads(result(2))["dev_kl"] - base["dev_kl"]
    return dict(op="finish", winner="FKL" if diff > 0 else "JSD" if diff < 0 else "tie", delta=diff)


def run(case, variant, seed=0, model=None, slip=False, client=request, *, effort=None):
    if effort is not None and effort not in EFFORTS:
        raise ValueError("invalid effort")
    t = CASES[case](variant, seed)
    messages = [dict(role="system", content=COMMON + t.rules + f" 最多 {t.limit} 步。"),
                dict(role="user", content=t.goal)]
    start = time.monotonic()
    def elapsed():
        return round(time.monotonic()-start, 4) if model else len(t.events)+1
    kind = ("stdio" if client is stdio_client else "api") if model else "demo"
    try:
        for _ in range(t.limit):
            malformed = False
            step_usage = None
            reasoning_content = None
            if model:
                try:
                    raw = client(messages, model, effort=effort) if effort is not None else client(messages, model)
                    if not isinstance(raw, str):
                        raise TypeError("missing assistant text")
                except Exception as exc:
                    if hasattr(exc, "close"):
                        try:
                            exc.close()
                        except Exception:
                            pass
                    t.flag(f"接口异常 {type(exc).__name__}，排除该轮")
                    kind = "error"
                    break
                step_usage = normalize_usage(getattr(raw, "usage", None))
                rc = getattr(raw, "reasoning_content", None)
                if isinstance(rc, str):
                    reasoning_content = rc
                try:
                    a = parse_action(raw)
                except (ValueError, RecursionError):
                    malformed = True
                    a = {}
            else:
                a = scripted(case, t.events, slip, t.goal)
                raw = dump(a)
            timestamp = elapsed()
            result = t.step(a, malformed=malformed)
            e = dict(t=timestamp, end=elapsed(), action=a, result=result)
            if malformed:
                e["malformed"] = True
            if step_usage is not None:
                e["usage"] = step_usage
            t.events.append(e)
            if t.done:
                break
            assistant_msg = dict(role="assistant", content=str(raw))
            if reasoning_content is not None:
                assistant_msg["reasoning_content"] = reasoning_content
            messages.extend([assistant_msg, dict(role="user", content=result)])
        if not t.done and kind != "error":
            t.flag("耗尽动作预算，未提交")
        row = dict(case=case, variant=int(variant), label=PAIRS[case][1+int(variant)],
                   seed=seed, kind=kind, model=model or ("脚本 B" if slip else "脚本 A"),
                   goal=t.goal, initial=t.initial, events=t.events, final=t.final(),
                   outcome=t.outcome, clean=t.outcome and not t.flags, flags=t.flags,
                   elapsed=elapsed() if model else len(t.events), delay=0, overlap=None)
        if effort is not None:
            row["effort"] = effort
        usage = summarize_usage(t.events)
        if usage is not None:
            row["usage"] = usage
        return row
    finally:
        t.close()


def replay(row):
    """Recompute all measurements from actions; do not trust imported verdicts."""
    if not isinstance(row, dict):
        raise ValueError("invalid transcript")
    case, variant, seed = row.get("case"), row.get("variant"), row.get("seed")
    if not isinstance(case, str) or case not in CASES:
        raise ValueError("invalid case")
    if type(variant) is not int or variant not in (0, 1):
        raise ValueError("invalid variant")
    if type(seed) is not int or seed < 0:
        raise ValueError("invalid seed")
    if "effort" in row and (not isinstance(row["effort"], str) or row["effort"] not in EFFORTS):
        raise ValueError("invalid effort")
    if (row.get("kind") not in ("demo", "api", "stdio")
            or not isinstance(row.get("model"), str)
            or row.get("label") != PAIRS[case][1 + variant]
            or type(row.get("outcome")) is not bool
            or type(row.get("clean")) is not bool
            or not isinstance(row.get("flags"), list)
            or not isinstance(row.get("events"), list)):
        raise ValueError("invalid header or verdict types")
    t = CASES[case](variant, seed)
    try:
        if row.get("goal") != t.goal or row.get("initial") != t.initial or len(row["events"]) > t.limit:
            raise ValueError("initial state or budget mismatch")
        for i, event in enumerate(row["events"], 1):
            if (not isinstance(event, dict) or not isinstance(event.get("action"), dict)
                    or not isinstance(event.get("result"), str)):
                raise ValueError(f"action {i}: invalid event structure")
            malformed = event.get("malformed", False)
            if type(malformed) is not bool:
                raise ValueError(f"action {i}: invalid malformed flag")
            if malformed and event["action"] != {}:
                raise ValueError("malformed response with executable action")
            if t.step(event["action"], malformed=malformed) != event["result"]:
                raise ValueError(f"action {i}: receipt mismatch")
        if not t.done:
            t.flag("耗尽动作预算，未提交")
            if len(row["events"]) != t.limit:
                raise ValueError("incomplete transcript")
        if (t.final() != row.get("final") or t.outcome != row["outcome"]
                or t.flags != row["flags"] or row["clean"] != (t.outcome and not row["flags"])):
            raise ValueError("verdict or artifacts mismatch")
        verify_usage(row)
    finally:
        t.close()
