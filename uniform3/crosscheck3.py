#!/usr/bin/env python3
"""crosscheck3.py blob3 scratch: blob3 tables for single random graphs vs a direct (definition-level) Python
computation.  Exercises 12-vertex input (second key word), complement input, all sizes r = 2..m-2."""
import sys, random, subprocess, itertools, os
blob, D = sys.argv[1], sys.argv[2]; random.seed(614)
def key(n, edges):
    w = 0
    for (i, j) in edges: i, j = min(i, j), max(i, j); w |= 1 << (j*(j-1)//2 + i)
    return f'{n} {w & (2**64-1):x} {w >> 64:x} 0\n'
def profile(n, adj, m):
    prof = 0
    for r in range(2, m-1):
        Ws = [W for W in itertools.combinations(range(n), r)]
        degs = [{w: sum(1 for x in W if x in adj[w]) for w in W} for W in Ws]
        if any(all(d >= 2 for d in dg.values()) for dg in degs): prof |= 1 << (3*(r-2))
        def covers(dg, A): return all(a in dg for a in A) and all(d + A.count(w) >= 2 for w, d in dg.items())
        if all(any(covers(dg, [s]) for dg in degs) for s in range(n)): prof |= 1 << (3*(r-2)+1)
        if all(any(covers(dg, [s1, s2]) for dg in degs) for s1 in range(n) for s2 in range(s1, n)): prof |= 1 << (3*(r-2)+2)
    return prof
def demands(n, adj, m, flag):
    xs = []
    for j in range(2, n+1):
        r = m-j
        if r < 2: continue
        for X in itertools.combinations(range(n), j):
            dg = [sum(1 for x in X if x in adj[v]) for v in X]
            if min(dg) == 0: continue
            E1 = sum(1 << v for v, d in zip(X, dg) if d == 1); a = bin(E1).count('1')
            if a <= 2: xs.append((E1, 1 << (3*(r-2)+a)))
    tab = {}; e = sum(len(a) for a in adj)//2
    for T in range(1 << n):
        ok = True
        for v in range(n):
            d = len(adj[v]); inT = T >> v & 1
            if flag == 1 and d + inT < 2: ok = False
            if flag >= 2 and d < 2: ok = False
            if flag == 3 and d + inT < 3: ok = False
        if not ok: continue
        Dm = 0
        for E1, bit in xs:
            if E1 & ~T == 0: Dm |= bit
        val = e + bin(T).count('1'); tab[Dm] = max(tab.get(Dm, -1), val)
    return tab
def run(args, text):
    out = os.path.join(D, 'cc.t'); subprocess.run([blob] + args + [out], input=text, text=True, capture_output=True, check=True)
    return {int(l.split()[0], 16): int(l.split()[1]) for l in open(out)}
bad = 0; tests = 0
for (n, m, p, comp) in [(12, 13, 0.85, 0), (12, 13, 0.2, 1), (12, 13, 0.3, 0), (11, 12, 0.25, 0), (11, 12, 0.25, 1), (12, 13, 0.12, 1), (12, 14, 0.5, 0), (10, 11, 0.3, 0)] * 3:
    while True:
        edges = [(i, j) for i in range(n) for j in range(i) if random.random() < p]
        real = [(i, j) for i in range(n) for j in range(i) if ((i, j) in edges) != bool(comp)]
        adj = [set() for _ in range(n)]
        for i, j in real: adj[i].add(j); adj[j].add(i)
        if min(len(a) for a in adj) >= 2: break
    got = run(['S', str(m), str(n), str(comp), '0-99'], key(n, edges)); exp = {profile(n, adj, m): len(real)}
    tests += 1; bad += got != exp; print(n, m, comp, len(real), len(exp), sorted(exp.items())[:2], file=sys.stderr)
for (n, m, p, comp, flag) in [(8, 12, 0.3, 0, 1), (9, 12, 0.35, 0, 1), (10, 12, 0.3, 0, 2), (10, 12, 0.3, 1, 2), (11, 13, 0.25, 0, 2), (11, 13, 0.2, 1, 3), (9, 11, 0.4, 0, 3), (10, 13, 0.25, 0, 1)]:
    while True:
        edges = [(i, j) for i in range(n) for j in range(i) if random.random() < p]
        real = [(i, j) for i in range(n) for j in range(i) if ((i, j) in edges) != bool(comp)]
        adj = [set() for _ in range(n)]
        for i, j in real: adj[i].add(j); adj[j].add(i)
        if min(len(a) for a in adj) >= (2 if flag >= 2 else 1): break
    got = run(['U', str(m), str(n), str(comp), str(flag), '0-99'], key(n, edges)); exp = demands(n, adj, m, flag)
    tests += 1; bad += got != exp; print(n, m, comp, len(real), len(exp), sorted(exp.items())[:2], file=sys.stderr)
print(f'crosscheck3: {tests} single-graph tables (S: 24, U: 8) compared with direct Python: {"ALL IDENTICAL" if bad == 0 else str(bad) + " DIFFER"}')
