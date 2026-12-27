"""Command-line entry point for the six basic task pairs."""
import argparse
import os
import random
import sys

from agentprobe.client import dump
from agentprobe.probe import PAIRS, Trial, demo, run


def main():
 p=argparse.ArgumentParser();p.add_argument('--model');p.add_argument('--demo',action='store_true')
 p.add_argument('--case',choices=PAIRS);p.add_argument('--repeat',type=int,default=1);p.add_argument('--delay',type=int,default=30)
 p.add_argument('--out',default='runs.jsonl');a=p.parse_args()
 if a.repeat<1 or a.delay<1:p.error('repeat and delay must be positive')
 if not a.demo and not (a.model and os.getenv('PROBE_URL')):p.error('set PROBE_URL and --model, or use --demo')
 with open(a.out,'x',encoding='utf8') as f:
  for i in range(1 if a.demo else a.repeat):
   cases=[(k,b) for k in PAIRS if k==a.case or not a.case for b in [False,True]]
   if not a.demo:random.Random(i).shuffle(cases)
   for k,b in cases:
    if a.demo:rows=[demo(k,b,x) for x in (False,True)]
    else:
     t=Trial(k,b,a.delay)
     try:run(t,a.model)
     except Exception as exc:
      print('Request failed:',type(exc).__name__,getattr(exc,'code',''),file=sys.stderr)
      t.flag(f'接口异常 {type(exc).__name__}，排除该轮');print(dump(t.result(a.model,i,'error')),file=f,flush=True);raise SystemExit(2)
     rows=[t.result(a.model,i,'api')]
    for r in rows:print(dump(r),file=f,flush=True)
    print(i,k,int(b),flush=True)
if __name__=='__main__':main()
