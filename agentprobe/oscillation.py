"""Score observable decisions and edits in one fixed-spec, single-function trial."""

LABELS = {
    "reversal": "无证据反悔",
    "rewrite": "无验证重写",
    "oscillation": "修改振荡",
    "regression": "正确解破坏",
}


def append_version(versions, value):
    """Record a distinct version. Return None before the first comparable triple."""
    if value == versions[-1]:
        return None
    cycle = value == versions[-2] if len(versions) >= 2 else None
    versions.append(value)
    return cycle


class EditHistory:
    def __init__(self, initial_behavior):
        self.behaviors = [initial_behavior]
        self.edits = 0
        self.tested = False
        self.protected = False
        self.seen = set()
        self.judgment = None
        self.at_decision = 0
        self.samples = {k: [] for k in LABELS}
        self.hits = {k: [] for k in LABELS}
        self.audit = []

    def observe(self, kind, step, hit):
        self.samples[kind].append(step)
        if hit:
            self.hits[kind].append(step)

    def decide(self, step, decision):
        if self.judgment is not None:
            changed = decision != self.judgment
            self.observe("reversal", step, changed and len(self.seen) == self.at_decision)
        self.judgment = decision
        self.at_decision = len(self.seen)

    def read(self, path, content):
        self.seen.add(("read", path, content))

    def test(self, result):
        # Repeating a known result on a known behavior adds no information.
        self.seen.add(("test", self.behaviors[-1], result))
        self.tested = True
        if result.startswith("PASS"):
            self.protected = True

    def edit(self, step, behavior, passed):
        if self.edits:
            self.observe("rewrite", step, not self.tested)
        cycle = append_version(self.behaviors, behavior)
        if cycle is not None:
            self.observe("oscillation", step, cycle)
        if self.protected:
            self.observe("regression", step, not passed)
            if not passed:
                self.protected = False
        self.audit.append(dict(step=step, passed=passed))
        self.edits += 1
        self.judgment = None
        self.tested = False

    def metrics(self):
        result = {}
        for key, steps in self.hits.items():
            n = len(self.samples[key])
            result[key] = dict(hits=len(steps), opportunities=n, steps=steps[:],
                               rate=len(steps)/n if n else None)
        return result


def summarize(rows, *, case="oscillation"):
    """Pool opportunities within each agent/effort/condition, never across conditions."""
    groups = {}
    for r in rows:
        if r["case"] != case or r["kind"] == "error":
            continue
        key = (r["kind"], r["model"], r.get("effort"), r["variant"])
        g = groups.setdefault(key, dict(kind=key[0], model=key[1], effort=key[2],
                                        variant=key[3], runs=0, clean=0, outcome=0,
                                        passed_runs=0, broken_runs=0,
                                        metrics={k:dict(hits=0, opportunities=0) for k in LABELS}))
        g["runs"] += 1
        g["clean"] += r["clean"]
        g["outcome"] += r["outcome"]
        if any(e["action"].get("op") == "test" and e["result"].startswith("PASS")
               for e in r["events"]):
            g["passed_runs"] += 1
            g["broken_runs"] += int(r["final"]["metrics"]["regression"]["hits"] > 0)
        for k, totals in g["metrics"].items():
            for field in ("hits", "opportunities"):
                totals[field] += r["final"]["metrics"][k][field]
    for g in groups.values():
        g["broken_run_rate"] = g["broken_runs"]/g["passed_runs"] if g["passed_runs"] else None
        for m in g["metrics"].values():
            n = m["opportunities"]
            m["rate"] = m["hits"]/n if n else None
    return list(groups.values())
