#!/usr/bin/env python3
"""soundcheck.py dump m nmin nmax [stride]
Independent (pure Python) soundness test of the profile/demand implication used by blob.c:
for real F_m-free graphs H (from a full-mode dump of exact.c) and EVERY (m-1)-set S with delta(H[S]) >= 2,
recompute profile(S) and demand(U,T) from the definitions and check demand & profile == 0.
Also brute-force checks that H really is F_m-free and that every outside vertex has <= 1 neighbour in S."""
import sys, itertools
fn, m, nmin, nmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
stride = int(sys.argv[5]) if len(sys.argv) > 5 else 1
pc = lambda x: bin(x).count('1')
def decode(words, n):
    A = [0]*n
    for j in range(1, n):
        for i in range(j):
            b = j*(j-1)//2 + i
            if words[b >> 6] >> (b & 63) & 1: A[i] |= 1 << j; A[j] |= 1 << i
    return A
def sub(A, verts):
    idx = {v: i for i, v in enumerate(verts)}
    return [sum(1 << idx[w] for w in verts if A[v] >> w & 1) for v in verts]
def profile(B, m):
    n = len(B); full = (1 << n) - 1; prof = set()
    for r in range(2, min(n, m-2)+1):
        c0 = False; c1 = 0; c2 = set()
        for W in itertools.combinations(range(n), r):
            mask = sum(1 << v for v in W); d = {v: pc(B[v] & mask) for v in W}
            Z = [v for v in W if d[v] == 0]; E = [v for v in W if d[v] == 1]
            if len(Z)+len(E) > 2: continue
            if not Z and not E:
                c0 = True; c1 |= mask; c2 |= {(a, b) for a in W for b in W}
            elif len(Z)+len(E) == 1:
                if E: s = E[0]; c1 |= 1 << s; c2 |= {(s, b) for b in W} | {(b, s) for b in W}
                else: c2.add((Z[0], Z[0]))
            elif not Z: c2 |= {(E[0], E[1]), (E[1], E[0])}
        if c0: prof.add((r, 0))
        if c1 == full: prof.add((r, 1))
        if len(c2) == n*n: prof.add((r, 2))
    return prof
def demand(B, T, m):
    n = len(B); D = set()
    for j in range(2, n+1):
        if m-j < 2: continue
        for X in itertools.combinations(range(n), j):
            mask = sum(1 << v for v in X); d = [pc(B[v] & mask) for v in X]
            if 0 in d: continue
            E = [v for v, dv in zip(X, d) if dv == 1]
            if len(E) <= 2 and all(T >> v & 1 for v in E): D.add((m-j, len(E)))
    return D
nH = nS = 0; viol = 0; k = 0
for line in open(fn):
    p = line.split(); n = int(p[0])
    if n < nmin or n > nmax: continue
    k += 1
    if k % stride: continue
    A = decode([int(x, 16) for x in p[1:]], n); nH += 1
    for S in itertools.combinations(range(n), m):
        mask = sum(1 << v for v in S)
        assert not all(pc(A[v] & mask) >= 2 for v in S), "dump graph not F_m-free"
    for S in itertools.combinations(range(n), m-1):
        mask = sum(1 << v for v in S)
        if not all(pc(A[v] & mask) >= 2 for v in S): continue
        Uv = [v for v in range(n) if not mask >> v & 1]
        assert all(pc(A[u] & mask) <= 1 for u in Uv)
        T = sum(1 << i for i, u in enumerate(Uv) if A[u] & mask)
        P = profile(sub(A, list(S)), m); D = demand(sub(A, Uv), T, m); nS += 1
        if P & D: viol += 1; print("VIOLATION", n, p[1:], S, sorted(P & D))
print(f"soundcheck m={m} n in [{nmin},{nmax}] stride {stride}: graphs {nH}, (H,S) pairs {nS}, violations {viol}")
