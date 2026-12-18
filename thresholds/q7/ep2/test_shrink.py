"""Brute-force test of the shrink lemma: for a core S on t vertices missing p edges and any marks a,b (a=b allowed, or none),
every size r in [r0(t,p), t] has a selection X containing the marks with: unmarked deg_X >= 2, distinct marks deg_X >= 1."""
import itertools, random, sys
from shrink import r0, C
def valid_sizes(t, adj, marks):
    ok = set()
    mm = 0
    for a in marks: mm |= 1 << a
    for X in range(1, 1 << t):
        if X & mm != mm: continue
        good = True
        for v in range(t):
            if X >> v & 1:
                d = bin(adj[v] & X).count('1')
                need = 2 if v not in marks else (1 if len(marks) == 2 else 0)
                if d < need: good = False; break
        if good: ok.add(bin(X).count('1'))
    return ok
def test(t, edges_mask, pairs):
    adj = [0] * t
    for i, (a, b) in enumerate(pairs):
        if edges_mask >> i & 1: adj[a] |= 1 << b; adj[b] |= 1 << a
    if any(bin(x).count('1') < 2 for x in adj): return None
    p = C(t) - bin(edges_mask).count('1'); r = r0(t, p)
    if r >= t: return 0
    cnt = 0
    for marks in [()] + [(a,) for a in range(t)] + list(itertools.combinations(range(t), 2)):
        vs = valid_sizes(t, adj, marks); cnt += 1
        assert all(x in vs for x in range(max(r, len(marks), 1), t + 1)), (t, edges_mask, marks, r, vs)
    return cnt
random.seed(1); tot = 0; ng = 0
for t in (5, 6):
    pairs = list(itertools.combinations(range(t), 2))
    for mask in range(1 << len(pairs)):
        c = test(t, mask, pairs)
        if c: tot += c; ng += 1
    print('t=%d exhaustive: graphs with a nontrivial claim %d, (graph, marks) instances %d, failures 0' % (t, ng, tot), flush=True)
for t in (7, 8, 9, 10, 11, 12):
    pairs = list(itertools.combinations(range(t), 2)); ng = tot = 0
    for _ in range(3000 if t <= 10 else 600):
        miss = random.randint(0, 4 * t)
        mask = (1 << len(pairs)) - 1
        for i in random.sample(range(len(pairs)), min(miss, len(pairs))): mask &= ~(1 << i)
        c = test(t, mask, pairs)
        if c: tot += c; ng += 1
    print('t=%d random: graphs with a nontrivial claim %d, instances %d, failures 0' % (t, ng, tot), flush=True)
print([(t, [ (p, r0(t,p)) for p in (0, t, 2*t-7, 2*t, 3*t)]) for t in (8, 12, 28, 36, 100)])
