"""Episode 2: recursive host exclusion for the residual fourth-threshold orders.
Imports the committed episode-1 module q4 (not modified).  Run: python3 -B excl.py m [lamoff]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.setrecursionlimit(100000)
import q4
from q4 import C, M, H4, P, cap, nopath
from functools import lru_cache
from collections import Counter
if not __debug__: raise RuntimeError("Assertions must be enabled")

_gir0 = q4.gir
def n0(dl, g):
    """Moore bound: minimum order of a graph with minimum degree >= dl and girth >= g (dl >= 2, g >= 3)."""
    i = g // 2
    if g % 2: return 1 + dl * sum((dl - 1) ** j for j in range(i))
    return 2 * sum((dl - 1) ** j for j in range(i))
@lru_cache(None)
def gir(v, g):
    c = _gir0(v, g)
    if g >= 4 and v >= g:
        dl = 2
        while n0(dl + 1, g) <= v: dl += 1
        c = min(c, dl + gir(v - 1, g))     # delete a vertex of minimum degree
    return c
q4.gir = gir          # q4.cap looks the name up at call time

@lru_cache(None)
def packmax(v, a):
    """max of sum C(x_i - 1) over disjoint blocks of sizes 3 <= x_i <= a-1 with total <= v."""
    best = [0] * (v + 1)
    for tot in range(1, v + 1):
        best[tot] = best[tot - 1]
        for x in range(3, min(a - 1, tot) + 1):
            best[tot] = max(best[tot], best[tot - x] + C(x - 1))
    return best[v]
def capBL(v, F):
    """Borderline interval lemma: forbidden run [a, g-1] with a >= 4 and 2a-3 < g.  Maximal cores of
    order below a are pairwise disjoint; keeping a spanning forest in each leaves girth >= g."""
    best = C(v); a = 3
    for g in range(3, v + 2):
        if g <= v and g in F: continue
        if a < g and a >= 4 and 2 * a - 3 < g:
            best = min(best, gir(v, g) + packmax(v, a))
        a = g + 1
    return best
def capP(v, F):
    c = min(cap(v, F), capBL(v, F))
    for r in F:
        if 3 <= r <= v: c = min(c, P(v, r))
    return c

STAT = Counter()
LOG = []
TRACE = []
MAXDEPTH = 6

def box(v, E, m, t, lo, hi, F, depth, path):
    """Host: v vertices, >= E edges, no core order in F (m in F).  S: a core of order t that has maximum
    order below m in the host, lo <= e(S) <= hi.  Returns True if this is shown impossible."""
    if lo > hi: return True
    if t in ALLOWED and not any(lo <= x <= hi for x in ALLOWED[t]): return True   # knowledge about all cores of order t in H
    STAT['boxes'] += 1
    d = m - t; u = v - t
    F2 = set(F) | set(range(t + 1, m + 1))
    if d >= 4 and E - hi > gir(u + 1, d + 1): return True
    b = E - hi - u
    h = (t - 1) // 2
    if d >= 2 or lo > C(t - h) + 2 * h:
        L = u
        while L and C(u) - C(L) + L < E - hi: L -= 1
        b = E - hi - L
    if b > C(u): return True
    b = max(b, 0)
    fs = {j for j in F2 if 3 <= j < t}
    fu = set(F2)
    def upd(fs, fu):
        small = {i for i in range(3, t) if i not in fs and lo > capP(t, fs | {i})} | {0, t}
        big = {i for i in range(3, u + 1) if i not in fu and b > capP(u, fu | {i})} | {0}
        nfu = {j - i for j in F2 for i in small if j - i >= 3}
        nfs = {j - i for j in F2 for i in big if 3 <= j - i < t}
        return nfs, nfu
    for _ in range(200):
        if lo > capP(t, fs) or b > capP(u, fu): return True
        nfs, nfu = upd(fs, fu)
        if nfs <= fs and nfu <= fu: break
        fs |= nfs; fu |= nfu
    # TU rule
    if nopath(t, C(t) - lo, 2 - d) and nopath(t, C(t) - lo, 3 - d):
        base = E - hi - u; cu = capP(u, fu)
        if all(base > capP(w, fu) or base + w > cu for w in range(u + 1)):
            STAT['TU'] += 1; return True
    if lo == hi:
        LOG.append('%sdepth %d: host (%d vertices, >=%d edges, avoiding %s); core of order %d with %d edges survives the box test; rest has %d vertices, >=%d edges, avoids %s; the core avoids %s' % ('  ' * depth, depth, v, E, sorted(F), t, lo, u, b, sorted(x for x in fu if x <= u), sorted(fs)))
        if depth < MAXDEPTH and excl(u, b, m, frozenset(fu), depth + 1, path + ((t, lo, b),)):
            STAT['rec'] += 1; return True
        TRACE.append(path + ((t, lo, b, tuple(sorted(fs)), tuple(sorted(fu))),))
        return False
    mid = (lo + hi) // 2
    r1 = box(v, E, m, t, lo, mid, F, depth, path)
    if not r1 and not ALL: return False
    r2 = box(v, E, m, t, mid + 1, hi, F, depth, path)
    return r1 and r2
ALL = False
ALLOWED = {}      # order t -> possible edge counts of any core of order t in H (from fat-mode Z tests)
CERT = [10, 12, 14, 18, 20, 22]          # episode 1 certificates (and Theorem 2 at m = 10)
MEMO = {}
def excl(v, e, m, F, depth=0, path=(), top=False):
    """True if no graph on v vertices with >= e edges avoids every core order in F (m in F)."""
    key = (v, e, m, F, top)
    if key in MEMO: return MEMO[key]
    STAT['excl'] += 1
    res = _excl(v, e, m, F, depth, path, top)
    MEMO[key] = res
    return res
def _excl(v, e, m, F, depth, path, top):
    if e > capP(v, F):
        LOG.append('%s-> host (%d vertices, >=%d edges, avoiding %s) impossible by the edge bound %d' % ('  ' * depth, v, e, sorted(x for x in F if x <= v), capP(v, F)))
        return True
    if not e > cap(v, set(range(3, m + 1))): return False      # some core of order below m must exist
    ok = True
    for t in range(min(m - 1, v), 2, -1):
        if t in F: continue
        hi = C(t)
        if top and m - t <= 2: hi = C(t) - (2 * t - 7) - 1       # near-complete cores: report 1, section 2
        n0len = len(TRACE)
        if not box(v, e, m, t, t, hi, F, depth, path):
            ok = False
            if not ALL: return False
    return ok

def run(m, lamoff=0, show=True):
    global ALL
    k = m - 2; N = H4(k) - 1; lam = 4 + lamoff
    E = C(m - 1) + N + lam; n = m - 1 + N
    TRACE.clear(); ALL = show
    r = excl(n, E, m, frozenset([m]), top=(lamoff == 0))
    return r

if __name__ == '__main__':
    m = int(sys.argv[1])
    q4.ok4m.update(x for x in CERT if x < m)     # only certificates at smaller orders
    lamoff = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    r = run(m, lamoff)
    print('m=%d F- excluded: %s  stats %s' % (m, r, dict(STAT)))
    seen = set()
    for tr in TRACE:
        key = tuple(x[:2] for x in tr)
        if key in seen: continue
        seen.add(key)
        print('  survivor path (t,s,b>=,...):', tr[:-1], tr[-1][:3], 'fs', list(tr[-1][3]), 'fu', list(tr[-1][4]))
        if len(seen) > 40: break
