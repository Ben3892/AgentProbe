from pathlib import Path
import json
from probe import PAIRS,dump
root=Path(__file__).parent
rows=[json.loads(x) for x in (root/'demo.jsonl').read_text(encoding='utf8').splitlines()]
(root/'AgentProbe.html').write_text((root/'template.html').read_text(encoding='utf8').replace('__DATA__',dump(rows).replace('<',r'\u003c')).replace('__PAIRS__',dump(PAIRS)),encoding='utf8')
