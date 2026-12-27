"""Offline checks. Synthetic replies only exist inside a disposable test directory."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pilot import CLI, MODEL, PLAN, check_tasks, name, research
from report import counts, scan
from transport import Transport, counters


class Smoke(unittest.TestCase):
    def test_plan(self):
        check_tasks()
        self.assertEqual(len(set(PLAN)), 12)
        self.assertEqual(sum(e == "low" for _, _, e in PLAN[::2]), 3)
        for first, second in zip(PLAN[::2], PLAN[1::2]):
            self.assertEqual(first[:2], second[:2])
            self.assertEqual({first[-1], second[-1]}, {"low", "high"})

    def test_pair_guards_and_missing_usage(self):
        self.assertIsNone(counters({"inputTokens": 1, "outputTokens": 2, "totalTokens": 3}))
        with TemporaryDirectory() as tmp:
            for key in PLAN[:2]:
                s, v, e = key
                row = research.run("oscillation", v, s, MODEL, effort=e,
                                   client=lambda *a, **kw: '{"op":"ask"}')
                row["kind"] = "stdio"
                audit = dict(model=MODEL, effort=e, tier="default", cli=CLI, isolated=True,
                             levels=["low", "high"], turns=[dict(model=MODEL, effort=e)])
                f = Path(tmp) / (name(key) + ".jsonl")
                f.write_text(json.dumps(row))
                f.with_suffix(".json").write_text(json.dumps(audit))
            rows, pairs, errors, missing, failed = scan(Path(tmp))
            self.assertEqual((pairs, errors, len(missing), failed), ([(0, 0)], [], 10, []))
            self.assertEqual(counts(list(rows.values()))[-4:], [None] * 4)
            audit["turns"][0]["effort"] = "low"
            f.with_suffix(".json").write_text(json.dumps(audit))
            self.assertEqual(scan(Path(tmp))[1], [])
            self.assertEqual(scan(Path(tmp))[-1], [name(key)])
            f.write_text('{"kind":"error"}')
            self.assertEqual(scan(Path(tmp))[2], [name(key)])

    def test_commentary_is_not_an_action(self):
        client = Transport("low", None)
        client.thread = "t"
        events = iter([
            dict(method="item/completed", params=dict(threadId="t", turnId="u",
                 item=dict(type="agentMessage", phase=phase, text=text)))
            for phase, text in [("commentary", "progress"), ("final_answer", '{"op":"test"}')]
        ] + [dict(method="turn/completed", params=dict(threadId="t", turn=dict(id="u", status="completed")))])
        client.receive = lambda: next(events)
        self.assertEqual(client.reply("u", {}), '{"op":"test"}')


if __name__ == "__main__":
    unittest.main()
