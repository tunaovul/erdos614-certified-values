#!/usr/bin/env python3
"""Independent brute-force verifier for certificates (no code shared with exact.c).
usage: verify.py certs/H_*.txt
A certificate line: 'WITNESS n=<n> m=<m> edges=<e> : a-b a-b ...' (edges of H, the complement of G).
Checks: (1) H is a simple graph on n vertices with exactly e edges;
        (2) [complement form] no m-subset S has min degree >= 2 in H[S];
        (3) [original form] in G = complement(H), every (k+2)-subset (k = m-2) induces max degree >= k;
        (4) e(G) = C(n,2) - e."""
import sys, re
from itertools import combinations
ok_all = True
for fn in sys.argv[1:]:
    line = open(fn).read().strip()
    r = re.match(r"WITNESS n=(\d+) m=(\d+) edges=(\d+) :(.*)", line)
    n, m, e = int(r.group(1)), int(r.group(2)), int(r.group(3)); k = m - 2
    E = set()
    for tok in r.group(4).split():
        a, b = map(int, tok.split("-")); assert 0 <= a < n and 0 <= b < n and a != b
        E.add(frozenset((a, b)))
    assert len(E) == e == len(r.group(4).split()), "edge count"
    H = [[False]*n for _ in range(n)]
    for ed in E:
        a, b = tuple(ed); H[a][b] = H[b][a] = True
    G = [[(i != j and not H[i][j]) for j in range(n)] for i in range(n)]
    eG = sum(G[i][j] for i in range(n) for j in range(i+1, n))
    assert eG == n*(n-1)//2 - e
    good = True
    for S in combinations(range(n), m):
        if min(sum(H[v][u] for u in S) for v in S) >= 2: good = False; break
        if max(sum(G[v][u] for u in S) for v in S) < k: good = False; break
    ok_all &= good
    print(f"{fn}: n={n} k={k} e(H)={e} e(G)={eG} -> {'OK: f(%d,%d) <= %d' % (n, k, eG) if good else 'FAIL'}")
sys.exit(0 if ok_all else 1)
