"""Tests of Lemmas A, B, C of PROOF_ALL_K.md on small graphs (definition-level brute force).
usage: python3 test_lemmas.py A|B|C [seed]"""
import sys, random
from itertools import combinations
from math import comb
def pc(x): return bin(x).count('1')
def is_core(adj, mask):
    x = mask
    while x:
        v = (x & -x).bit_length()-1
        if pc(adj[v] & mask) < 2: return False
        x &= x-1
    return mask != 0
def spectrum(adj, N):
    """set of orders of vertex sets inducing min degree >= 2 (peeling prunes most masks)"""
    S = set()
    for mask in range(1, 1 << N):
        if pc(mask) >= 3 and pc(mask) not in S and is_core(adj, mask): S.add(pc(mask))
    return S
def spectrum_sets(adj, N):
    return [mask for mask in range(1, 1 << N) if pc(mask) >= 3 and is_core(adj, mask)]
def edges(adj): return sum(pc(a) for a in adj)//2
def mk(N, E):
    adj = [0]*N
    for u, v in E: adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj
def band(N, r): return comb(r-1, 2) + N - r + 1
def hi_dense(N, e):
    h = (N+3)//2
    while h+1 <= N and e > band(N, h+1): h += 1
    return h

# ---------------- Lemma A: e > N^2/4, N >= 7  =>  r-cores for all 3 <= r <= hi_dense(N,e)
def testA(seed):
    rnd = random.Random(seed); n = 0; viol = 0
    def one(N, E):
        nonlocal n, viol
        adj = mk(N, E); e = edges(adj)
        if 4*e <= N*N: return
        n += 1
        sp = spectrum(adj, N); h = hi_dense(N, e)
        if not all(r in sp for r in range(3, h+1)):
            viol += 1; print('VIOLATION A', N, e, sorted(E), sorted(sp), h)
    for N in range(7, 14):
        allE = list(combinations(range(N), 2))
        emin = N*N//4 + 1
        reps = 400 if N <= 11 else 120
        for _ in range(reps):
            # (1) random with few edges above Mantel  (2) bipartite-plus  (3) clique-plus-sparse  (4) random dense
            one(N, rnd.sample(allE, rnd.randint(emin, min(len(allE), emin + N))))
            a = N//2; bip = [(u, v) for u in range(a) for v in range(a, N)]
            rest = [x for x in allE if x not in bip]
            one(N, bip + rnd.sample(rest, rnd.randint(1, 4)))
            r = rnd.randint(4, N-1); cl = list(combinations(range(r), 2))
            rest = [x for x in allE if x not in cl]
            one(N, cl + rnd.sample(rest, rnd.randint(0, min(len(rest), 2*N))))
            one(N, rnd.sample(allE, rnd.randint(emin, len(allE))))
            # (5) unbalanced complete multipartite-ish / K_{1,..} joins
            b = rnd.randint(1, N-2); E = [(u, v) for u in range(b) for v in range(u+1, N)]
            rest = [x for x in allE if x not in E]; one(N, E + rnd.sample(rest, min(len(rest), rnd.randint(0, 3))))
    # exhaustive N = 7 near the threshold (e = 13, 14: the tight end)
    N = 7; allE = list(combinations(range(N), 2))
    for e in (13, 14):
        for E in combinations(allE, e): one(N, E)
    print('Lemma A: %d dense graphs tested, %d violations' % (n, viol))

# ---------------- Lemma B (growth): S on M = m-1 vertices, min degree >= 2, p <= m-4 = M-3 missing edges.
# For all a, b (a = b allowed) and all 3 <= r <= m-2 = M-1 there is W, |W| = r, a, b in W,
# every w in W \ {a,b} with >= 2 neighbours in W, and (a != b) a, b with >= 1 neighbour in W.
def okW(adj, W, a, b):
    x = W
    while x:
        v = (x & -x).bit_length()-1; x &= x-1
        d = pc(adj[v] & W)
        need = 2 - ((v == a) + (v == b))
        if d < need: return False
    return True
def lemmaB_graph(M, comp_edges):
    full = (1 << M) - 1
    adj = [full & ~(1 << v) for v in range(M)]
    for u, v in comp_edges: adj[u] &= ~(1 << v); adj[v] &= ~(1 << u)
    if min(pc(a) for a in adj) < 2: return None
    for a in range(M):
        for b in range(a, M):
            for r in range(3, M):
                found = False
                for W in combinations(range(M), r):
                    if a in W and b in W:
                        mask = sum(1 << w for w in W)
                        if okW(adj, mask, a, b): found = True; break
                if not found: return (a, b, r)
    return True
def testB(seed):
    rnd = random.Random(seed); n = 0; viol = 0
    for M in range(4, 8):                       # exhaustive, m = M+1 = 5..8
        allE = list(combinations(range(M), 2))
        for p in range(0, M-2):
            for ce in combinations(allE, p):
                res = lemmaB_graph(M, ce)
                if res is None: continue
                n += 1
                if res is not True: viol += 1; print('VIOLATION B', M, ce, res)
    print('Lemma B exhaustive M = 4..7: %d graphs, %d violations' % (n, viol)); n0 = n
    for M in range(8, 12):                      # random, concentrated complements (stars, cliques) included
        allE = list(combinations(range(M), 2))
        for _ in range(250 if M <= 9 else 60):
            p = M-3
            kind = rnd.randint(0, 2)
            if kind == 0: ce = rnd.sample(allE, p)
            elif kind == 1:
                c = rnd.randrange(M); st = [tuple(sorted((c, v))) for v in range(M) if v != c]
                ce = rnd.sample(st, min(p, M-3))          # star complement: one vertex of S-degree >= 2
            else:
                k = 3
                while comb(k+1, 2) <= p: k += 1
                ce = list(combinations(rnd.sample(range(M), k), 2))[:p]
            res = lemmaB_graph(M, ce)
            if res is None: continue
            n += 1
            if res is not True: viol += 1; print('VIOLATION B', M, ce, res)
    print('Lemma B random M = 8..11: %d graphs, %d violations' % (n-n0, viol))

# ---------------- Lemma C (gap structure).  G a core on M vertices, l >= 0, top in {1, 2}:
# no core of G has order in [l+1, M-top]  (top = 2: S-type, orders M-1, M allowed; top = 1: U-type, only M),
# 2l <= M-top, l+1 <= M-top.  Q = union of the cores of order <= l, q = |Q|.
# Claim: q = 0 => G is a cycle C_M (M >= 6);  q >= 3 and M-q >= 5 => G - Q is a path whose two ends have exactly one
# neighbour in Q each, the other vertices none; so e(G) = e(Q) + M - q + 1.
def lemmaC_check(adj, N):
    cores = spectrum_sets(adj, N)
    full = (1 << N) - 1
    if full not in cores: return 0, 0
    sizes = set(pc(c) for c in cores)
    tested = viol = 0
    for top in (1, 2):
        for l in range(0, N):
            if not (2*l <= N-top and l+1 <= N-top): continue
            if any(l+1 <= s <= N-top for s in sizes): continue
            Q = 0
            for c in cores:
                if pc(c) <= l: Q |= c
            q = pc(Q); e = edges(adj)
            if q == 0:
                if N >= 6:
                    tested += 1
                    if e != N: viol += 1; print('VIOLATION C0', N, adj, l, top)
                continue
            if N - q < 5: continue
            tested += 1
            R = full & ~Q
            eQ = sum(pc(adj[v] & Q) for v in range(N) if Q >> v & 1)//2
            eR = sum(pc(adj[v] & R) for v in range(N) if R >> v & 1)//2
            att = [pc(adj[v] & Q) for v in range(N) if R >> v & 1]
            degR = [pc(adj[v] & R) for v in range(N) if R >> v & 1]
            good = (q <= l and e == eQ + N - q + 1 and eR == N-q-1 and sorted(att) == [0]*(N-q-2) + [1, 1]
                    and sorted(degR) == [1, 1] + [2]*(N-q-2)
                    and all((d == 1) == (a == 1) for d, a in zip(degR, att)))
            if not good: viol += 1; print('VIOLATION C', N, adj, l, top, q)
    return tested, viol
def testC(seed):
    rnd = random.Random(seed); tot = v = 0; hyp = 0
    for N in range(9, 14):
        allE = list(combinations(range(N), 2))
        for _ in range(500 if N <= 11 else 150):
            # canonical: core Q on q vertices + path attached at its two ends, then 0..2 random mutations
            q = rnd.randint(3, max(3, (N-1)//2 - 1))
            while True:
                EQ = [x for x in combinations(range(q), 2) if rnd.random() < rnd.choice([0.5, 0.8, 1.0])]
                if all(pc(a) >= 2 for a in mk(q, EQ)): break
            E = set(EQ) | {(i, i+1) for i in range(q, N-1)} | {(rnd.randrange(q), q), (rnd.randrange(q), N-1)}
            for _ in range(rnd.randint(0, 2)):
                x = rnd.choice(allE)
                if x in E and rnd.random() < 0.5: E.discard(x)
                else: E.add(x)
            t, w = lemmaC_check(mk(N, E), N); tot += t; v += w
            # sparse random cores: cycle plus few chords / theta graphs / two cycles sharing a path
            E = {(i, (i+1) % N) if i+1 < N else (0, N-1) for i in range(N)}
            for _ in range(rnd.randint(0, 3)): E.add(rnd.choice(allE))
            t, w = lemmaC_check(mk(N, E), N); tot += t; v += w
    print('Lemma C: %d (graph, l, type) instances satisfying the hypotheses, %d violations' % (tot, v))

if __name__ == '__main__':
    which = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    {'A': testA, 'B': testB, 'C': testC}[which](seed)
