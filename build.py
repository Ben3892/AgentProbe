"""Rebuild the standalone trace viewer and community review pages."""
import json
from pathlib import Path
from reviews.build import build as build_reviews
from agentprobe.client import dump
from agentprobe.probe import PAIRS
from agentprobe.research import PAIRS as RESEARCH_PAIRS

root = Path(__file__).resolve().parent
rows = [json.loads(line)
        for filename in ("demo.jsonl", "research-demo.jsonl")
        for line in (root / "examples" / filename).read_text(encoding="utf8").splitlines()]
template = (root / "web" / "template.html").read_text(encoding="utf8")
html = template.replace("__PAIRS__", dump(PAIRS | RESEARCH_PAIRS))
html = html.replace("__DATA__", dump(rows).replace("<", r"\u003c"))
(root / "web" / "AgentProbe.html").write_text(html, encoding="utf8")
build_reviews(root)
