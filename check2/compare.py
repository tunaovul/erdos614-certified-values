#!/usr/bin/env python3
"""Compare this chain's ex*(n,m) (logs/ext/chain_m*.txt) with the values reported in exact_1.md."""
import re, glob, os
theirs = {6:(6,"11 12 13 15 17 18 20 22 24 25 27 29 32 33 35"),7:(7,"16 17 18 19 21 22 24 25 27 29 31 33 36 37"),
 8:(8,"22 23 24 25 26 28 29 31 32 34 35 37 38"),9:(9,"29 30 31 32 33 34 36 37 38 40 41"),10:(10,"37 38 39 40 41 42 43 45 46"),
 11:(11,"46 47 48 49 50 51 52"),5:(5,"7 8 10 13 14 16 18 21 24 28 29 32 35 39 42 46 50 55 56"),4:(4,"4 6 7 9 11 13 16 18 21 24 27 30 33 36 39 42 46")}
here = os.path.dirname(os.path.abspath(__file__))
for m in sorted(theirs):
    n0, s = theirs[m]; T = {n0+i: int(x) for i, x in enumerate(s.split())}
    mine = {}
    p = os.path.join(here, 'logs', 'ext', f'chain_m{m}.txt')
    if os.path.exists(p):
        for l in open(p):
            g = re.match(r'm=(\d+) n=(\d+) ex\*=(\d+)', l)
            if g: mine[int(g.group(2))] = int(g.group(3))
    both = sorted(set(T) & set(mine))
    if not both: print(f"m={m}: not run"); continue
    dis = [n for n in both if T[n] != mine[n]]
    print(f"m={m} (k={m-2}): compared n={both[0]}..{both[-1]}: {'ALL AGREE' if not dis else 'DISAGREE at '+str(dis)}; "
          f"not re-done here: {sorted(set(T)-set(mine))}; mine: {' '.join(str(mine[n]) for n in both)}")
