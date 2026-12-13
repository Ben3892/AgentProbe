"""Rebuild the standalone viewer from both trace collections."""
import json
from pathlib import Path
from probe import PAIRS, dump
from research import PAIRS as RESEARCH_PAIRS

root = Path(__file__).resolve().parent
rows = [json.loads(line)
        for filename in ("demo.jsonl", "research-demo.jsonl")
        for line in (root / filename).read_text(encoding="utf8").splitlines()]
template = (root / "template.html").read_text(encoding="utf8")
html = template.replace("__PAIRS__", dump(PAIRS | RESEARCH_PAIRS))
html = html.replace("__DATA__", dump(rows).replace("<", r"\u003c"))
(root / "AgentProbe.html").write_text(html, encoding="utf8")
