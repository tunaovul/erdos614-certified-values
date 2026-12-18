"""Soundness controls for excl.excl: it must never exclude a host that exists.
(1) every exact table cell: (v, X(v,r)) avoiding {r} exists.
(2) brute force over all graphs on v <= 6 vertices: for every set F of core orders with max m,
    the true maximum edge count e*(v,F) must not be excluded; report how often e*+1 is excluded."""
import sys, itertools
import excl as X
import q4
from q4 import C
bad = 0; n1 = 0
for (v, r), e in sorted(q4.exact.items()):
    if r < 4 or v < r: continue
    X.MEMO.clear(); q4.ok4m.clear()
    n1 += 1
    if X.excl(v, e, r, frozenset([r])): bad += 1; print('WRONG exclusion at table cell', v, r, e)
print('table cells tested: %d, wrong exclusions: %d' % (n1, bad))
tight = tot = 0
for v in range(4, 7):
    pairs = list(itertools.combinations(range(v), 2))
    best = {}
    for mask in range(1 << len(pairs)):
        adj = [0] * v; e = 0
        for i, (a, b) in enumerate(pairs):
            if mask >> i & 1: adj[a] |= 1 << b; adj[b] |= 1 << a; e += 1
        orders = set()
        for S in range(1, 1 << v):
            if all(bin(adj[i] & S).count('1') >= 2 for i in range(v) if S >> i & 1): orders.add(bin(S).count('1'))
        key = frozenset(orders)
        if best.get(key, -1) < e: best[key] = e
    for k in range(1, v - 1):
        for F in itertools.combinations(range(3, v + 1), k):
            F = frozenset(F); m = max(F)
            if m < 4: continue
            em = max(e for o, e in best.items() if not (o & F))
            X.MEMO.clear()
            tot += 1
            if X.excl(v, em, m, F): bad += 1; print('WRONG exclusion', v, sorted(F), em)
            if em + 1 > C(v) or X.excl(v, em + 1, m, F): tight += 1
print('brute-force hosts tested: %d, wrong exclusions: %d, tight (e*+1 excluded): %d' % (tot, bad, tight))
