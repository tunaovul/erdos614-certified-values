"""End-to-end test of the two-blob statements proved in PROOF_ALL_K.md (independent of the proof):
 TB-band(m,t): S a core on m-1 vertices, U any graph on t+1 <= m-3 vertices, every u in U with <= 1 neighbour in S,
               e(S)+e(U)+|T| >= C(m-1,2)+t+2   =>  the union has a core of order m.
 TB-bdry(m):   the same with |U| = m-2, U a core, e >= C(m-1,2)+m.
Structured seeds are made F_m-free by deletions, then extended greedily to edge-maximal F_m-free two-blob graphs;
the statement says they stay strictly below the threshold.  usage: python3 test_twoblob.py m reps seed"""
import sys, random
from math import comb
from itertools import combinations
def pc(x): return bin(x).count('1')
def has_core(adj, n, m):
    x = (1 << m) - 1; lim = 1 << n
    while x < lim:
        y = x; ok = True
        while y:
            v = (y & -y).bit_length()-1; y &= y-1
            if pc(adj[v] & x) < 2: ok = False; break
        if ok: return True
        c = x & -x; r = x + c; x = (((r ^ x) >> 2)//c) | r
    return False
def build(m, t, bdry, rnd):
    nS = m-1; nU = m-2 if bdry else t+1; n = nS+nU
    E = set()
    def add(u, v):
        if u != v: E.add((min(u, v), max(u, v)))
    # S: clique on a vertices, the rest a path whose ends go to the clique; then delete/add a few edges
    a = rnd.choice([nS, nS, nS, nS-2, nS-3] + list(range(3, nS+1)))
    if a == nS-1: a = nS
    for u, v in combinations(range(a), 2): add(u, v)
    for i in range(a, nS-1): add(i, i+1)
    if a < nS: add(rnd.randrange(a), a); add(rnd.randrange(a), nS-1)
    for _ in range(rnd.choice([0, 0, 1, 2, 4])):
        e = rnd.choice(sorted(E)); E.discard(e)
    # U: clique on b vertices + random forest on the rest (+ a cycle through everything in the boundary case)
    Uv = list(range(nS, n))
    b = rnd.choice([0, 0, 0, 3, 4] + list(range(3, nU+1)))
    if bdry and b == 0:
        for i in range(nU): add(Uv[i], Uv[(i+1) % nU])
    else:
        for u, v in combinations(Uv[:b], 2): add(u, v)
        for i in range(max(b, 1), nU):
            if rnd.random() < 0.85: add(Uv[i], Uv[rnd.randrange(i)])
            if bdry: add(Uv[i], Uv[rnd.randrange(i)])
    cross = {}
    for u in Uv:
        if rnd.random() < rnd.choice([0.1, 0.5, 1.0]): cross[u] = rnd.randrange(nS)
    def adjof():
        adj = [0]*n
        for u, v in E: adj[u] |= 1 << v; adj[v] |= 1 << u
        return adj
    adj = adjof()
    Smask = (1 << nS) - 1; Umask = ((1 << n) - 1) ^ Smask
    # repair: S must be a core; in the boundary case U must be a core
    for v in range(nS):
        while pc(adj[v] & Smask) < 2:
            w = rnd.choice([w for w in range(nS) if w != v and not adj[v] >> w & 1]); add(v, w); adj = adjof()
    if bdry:
        for v in Uv:
            while pc(adj[v] & Umask) < 2:
                w = rnd.choice([w for w in Uv if w != v and not adj[v] >> w & 1]); add(v, w); adj = adjof()
    target = comb(m-1, 2) + (m if bdry else t+2)
    return n, nS, Uv, E, cross, target, Smask, Umask
def greedy(m, t, bdry, rnd):
    """seed -> make F_m-free by deletions that keep S (and U at the boundary) a core -> greedy maximal F_m-free"""
    n, nS, Uv, E, cross, target, Smask, Umask = build(m, t, bdry, rnd)
    def adjof():
        adj = [0]*n
        for u, v in E: adj[u] |= 1 << v; adj[v] |= 1 << u
        for u, s in cross.items(): adj[u] |= 1 << s; adj[s] |= 1 << u
        return adj
    tries = 0
    while has_core(adjof(), n, m):
        tries += 1
        if tries > 400: return None
        if cross and rnd.random() < 0.3:
            del cross[rnd.choice(sorted(cross))]; continue
        e = rnd.choice(sorted(E)); E.discard(e); adj = adjof()
        okS = all(pc(adj[v] & Smask) >= 2 for v in range(nS))
        okU = (not bdry) or all(pc(adj[v] & Umask) >= 2 for v in Uv)
        if not (okS and okU): E.add(e)
    cand = [('e', x) for x in list(combinations(range(nS), 2)) + list(combinations(Uv, 2)) if x not in E]
    cand += [('c', (u, s)) for u in Uv if u not in cross for s in range(nS)]
    rnd.shuffle(cand)
    # bias: sometimes try all attachments first, sometimes all U edges first, sometimes all S edges first
    mode = rnd.randint(0, 3)
    if mode == 1: cand.sort(key=lambda c: c[0] != 'c')
    if mode == 2: cand.sort(key=lambda c: not (c[0] == 'e' and c[1][0] >= nS))
    if mode == 3: cand.sort(key=lambda c: not (c[0] == 'e' and c[1][1] < nS))
    for kind, x in cand:
        if kind == 'c':
            if x[0] in cross: continue
            cross[x[0]] = x[1]
            if has_core(adjof(), n, m): del cross[x[0]]
        else:
            E.add(x)
            if has_core(adjof(), n, m): E.discard(x)
    return len(E) + len(cross), target, (sorted(E), sorted(cross.items()))
if __name__ == '__main__':
    m, reps, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rnd = random.Random(seed); tested = bad = 0; best = {}
    for i in range(reps):
        bdry = (i % 3 == 0)
        t = m-3 if bdry else rnd.choice([m-4, m-4, m-5, rnd.randint(1, m-4)])
        r = greedy(m, t, bdry, rnd)
        if r is None: continue
        e, target, G = r
        tested += 1
        key = ('bdry' if bdry else 'band', t)
        best[key] = max(best.get(key, (0, 0)), (e, target))
        if e >= target:
            bad += 1; print('COUNTEREXAMPLE', m, t, bdry, e, target, G)
    for key in sorted(best): print('  %s t=%d: max F_m-free two-blob edges found %d, threshold %d' % (key[0], key[1], best[key][0], best[key][1]))
    print('two-blob m=%d: %d greedy-maximal F_m-free configurations, %d at/above the threshold' % (m, tested, bad))
