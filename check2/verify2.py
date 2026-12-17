#!/usr/bin/env python3
"""Independent certificate verifier (check2). For each file 'WITNESS n=.. m=.. edges=.. : u-v ...':
(1) H has the stated number of edges, is simple; (2) no m-subset S of V has min degree >= 2 in H[S];
(3) original form: in G = complement(H), every (k+2)-set (k = m-2) has a vertex of degree >= k in G[S]."""
import sys, re, itertools
def check(path):
    s = open(path).read()
    n, m, e = (int(re.search(k + r'=(\d+)', s).group(1)) for k in ('n', 'm', 'edges'))
    edges = {tuple(sorted(map(int, p.split('-')))) for p in s.split(':')[1].split()}
    assert len(edges) == e and all(0 <= u < v < n for u, v in edges), path
    adj = [0]*n
    for u, v in edges: adj[u] |= 1 << v; adj[v] |= 1 << u
    full = (1 << n) - 1
    cadj = [full & ~adj[v] & ~(1 << v) for v in range(n)]
    k = m - 2
    for S in itertools.combinations(range(n), m):
        mask = 0
        for v in S: mask |= 1 << v
        if all(bin(adj[v] & mask).count('1') >= 2 for v in S): return False, (n, m, e)
        if max(bin(cadj[v] & mask).count('1') for v in S) < k: return False, (n, m, e)
    return True, (n, m, e)
bad = 0
for p in sys.argv[1:]:
    ok, (n, m, e) = check(p)
    f = n*(n-1)//2 - e
    print(f"{'OK ' if ok else 'BAD'} n={n} m={m} e(H)={e} => ex*({n},{m})>={e}, f({n},{m-2})<={f}  {p.split('/')[-1]}", flush=True)
    bad += not ok
print('ALL OK' if not bad else f'{bad} BAD')
