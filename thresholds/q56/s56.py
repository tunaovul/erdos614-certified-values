"""Shipped only because q7/ep2/s7.py imports it: the stage-5 and stage-6 results this file prints on its own are unrefereed and NOT claimed.
Fifth and sixth thresholds at small k; imports q4 and
q4/ep2/excl unchanged and replaces their bounds P and gir at run time by sharper valid ones.
Usage: python3 -B s56.py stage5 | stage6 | cell m N lam | scan k"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'q4'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'q4', 'ep2'))
sys.setrecursionlimit(100000)
from functools import lru_cache
from collections import Counter
from math import isqrt
import q4, excl as X
from q4 import C, M, J, D, H4
if not __debug__: raise RuntimeError("Assertions must be enabled")

def H5(k): return -(-8 * k // 3) - 4 + (k % 6 in (1, 3))
def H6(k): return 3 * k - 5
def R7(k): return -(-54 * k // 17) - 6

# ---------------------------------------------------------------- rank bounds (REPORT3 section 3, g >= 7)
def minorder(beta, g, designated=False):
    """Lower bound for the order of a graph of girth >= g >= 7 and cycle rank >= beta; if designated,
    all cycles through one given vertex have length >= g+1."""
    assert g >= 7
    if beta <= 0: return 0
    if beta == 1: return g + designated
    if beta == 2: return (3 * g + 1) // 2 - 1 + designated
    if beta == 3: return 2 * g - 2 + designated
    if beta == 4: return H4(g) + designated
    if beta == 5: return H5(g) + designated
    if beta == 6: return H6(g) + designated
    b7 = max(R7(g), H6(g) + 2) if designated else R7(g)      # designated rank 7: report section 2
    if beta == 7: return b7
    if 2 * (beta - 1) < M(g): return R7(g) + beta - 7           # Lemma R increments from the rank-7 base
    return R7(g)

_gir_prev = X.gir
@lru_cache(None)
def gir(v, g):
    c = _gir_prev(v, g)
    if g >= 7 and v >= g:
        if v < H5(g): c = min(c, v + 3)
        elif v < H6(g): c = min(c, v + 4)
        elif v < R7(g): c = min(c, v + 5)
        else:
            bmax = 7 + v - R7(g)
            if 2 * bmax < M(g): c = min(c, v - 1 + bmax)
    if g >= 4 and v >= g:
        dl = 2
        while X.n0(dl + 1, g) <= v: dl += 1
        c = min(c, dl + gir(v - 1, g))
    return c
X.gir = gir; q4.gir = gir

# ---------------------------------------------------------------- bound P for X(n, r)
OK4P = set()     # r with saving <= 4 at N = H_4 proved
OK5M = set()     # r with saving <= 4 for N <= H_5 - 1 proved
OK5P = set()     # r with saving <= 5 at N = H_5 proved
OK6M = set()     # r with saving <= 5 for N <= H_6 - 1 proved
EXTRA = {}       # (n, r) -> proved upper bound for X(n, r) (cells certified in this run)
@lru_cache(None)
def P(n, r):
    assert r >= 3
    if n < r: return C(n)
    if r == 3: return n * n // 4
    if n <= 2 * r - 3: return C(r - 1) + n - r + 1 + (n == 2 * r - 3)
    if r >= 6 and n <= D(r): return C(r - 1) + n - r + 2 + (n == D(r))
    if r >= 10 and n <= 3 * r - 7: return C(r - 1) + n - r + 3 + (n == 3 * r - 7)
    if (n, r) in q4.exact and n <= 20: return q4.exact[n, r]
    if (n, r) in EXTRA: return EXTRA[n, r]
    N = n - r + 1; k = r - 2
    if r >= 9 and N <= H4(k) - 1: return C(r - 1) + N + 3          # Q_4 = H_4, k >= 7
    if r >= 9 and N == H4(k) and r in OK4P: return C(r - 1) + N + 4
    if r in OK5M and N <= H5(k) - 1: return C(r - 1) + N + 4
    if r in OK5P and N == H5(k): return C(r - 1) + N + 5
    if r in OK6M and N <= H6(k) - 1: return C(r - 1) + N + 5
    if r == 4: return (n + isqrt(n * n * (4 * n - 3))) // 4
    return n * P(n - 1, r) // (n - 2)
q4.P = P; X.P = P

def reset():
    P.cache_clear(); gir.cache_clear(); _gir_prev.cache_clear(); X._gir0.cache_clear(); X.MEMO.clear(); X.ALLOWED.clear(); X.TRACE.clear(); X.LOG.clear()

# ---------------------------------------------------------------- near-complete cores
def nearcomplete_ok(m, N, lam, d):
    """True if no closed core S of order t = m-d (d = 1, 2) with p <= 2t-7 missing edges can occur:
    by REPORT2 section 2.4 the contraction H/S has girth >= k, and cycles through S have length >= k+1 when p <= t-3."""
    k = m - 2; t = m - d
    if k < 7: return False
    if d == 1:      # N+1 vertices, rank >= lam + p
        return N + 1 < minorder(lam, k, True) and N + 1 < minorder(lam + t - 2, k)
    return N + 2 < minorder(lam + k - 1, k)          # N+2 vertices, >= N+lam+k+p edges

def knowledge(m, N, lam, dmax=9):
    """Episode-2 knowledge sets for the cell (m, N, lam): ALLOWED[t] contains e(S) for every core S of order t."""
    out = {}
    for d in range(1, min(dmax, m - 4) + 1):
        t = m - d
        smin = max([t + 1] + [max(out[m - e]) - (d - e) + 1 for e in range(1, d)])
        hi = C(t)
        if d <= 2 and nearcomplete_ok(m, N, lam, d): hi = C(t) - (2 * t - 7) - 1
        s0 = len(q4.SURV)
        q4.test(m, N, lam, d, smin, hi, Counter(), False)
        sv = [x[3] for x in q4.SURV[s0:]]; del q4.SURV[s0:]
        out[t] = list(range(t, min(smin, C(t) + 1))) + sv
    return out

def decide_old(m, N, lam, verbose=False):
    """True if it is shown that no m-core-free graph on m-1+N vertices has >= C(m-1)+N+lam edges."""
    reset()
    q4.ok4m.clear(); q4.ok4p.clear()
    E = C(m - 1) + N + lam; n = m - 1 + N
    X.ALLOWED.update(knowledge(m, N, lam))
    X.MEMO.clear(); X.ALL = verbose
    nc = (nearcomplete_ok(m, N, lam, 1), nearcomplete_ok(m, N, lam, 2))
    r = excl_top(n, E, m, nc)
    if verbose:
        print('   near-complete exclusion d=1,2:', nc, ' allowed:', {t: (v if len(v) < 8 else [v[0], '..', v[-1]]) for t, v in X.ALLOWED.items()})
        seen = set()
        for tr in X.TRACE:
            key = tuple(x[:2] for x in tr)
            if key in seen: continue
            seen.add(key); print('   survivor path (t,s,b>=):', tr[:-1], tr[-1][:3], 'fs', list(tr[-1][3]), 'fu', [x for x in tr[-1][4] if x <= n])
            if len(seen) > 12: break
    return r

def excl_top(n, E, m, nc):
    F = frozenset([m])
    if E > X.capP(n, F): return True
    if not E > X.cap(n, set(range(3, m + 1))): return False
    ok = True
    for t in range(min(m - 1, n), 2, -1):
        d = m - t; hi = C(t)
        if d <= 2 and nc[d - 1]: hi = C(t) - (2 * t - 7) - 1
        if not X.box(n, E, m, t, t, hi, F, 0, ()):
            ok = False
            if not X.ALL: return False
    return ok

# ---------------------------------------------------------------- excess-maximal core (REPORT3 section 4.1)
HCAP = [None]          # (m, h) while a branch with maximal excess h is analysed
@lru_cache(None)
def Lcap(v, m, h):
    """Property 3: if every core of order < m has excess e-v <= h and there is no m-core,
    a set of v <= m vertices spans at most v+h edges; larger sets by averaging."""
    if v <= m: return min(C(v), v + h)
    return v * Lcap(v - 1, m, h) // (v - 2)
_capP0 = X.capP
def capP(v, F):
    c = _capP0(v, F)
    if HCAP[0] is not None: c = min(c, Lcap(v, *HCAP[0]))
    return c
X.capP = capP

MINDEG = [True]
def emtest(m, N, lam, d, lo, hi, out):
    """Box test for an excess-maximal core S of order t = m-d with lo <= e(S) <= hi (fat-mode rules of
    q4.test, plus property 3, plus minimum degree 2 at attached vertices from the earliest counterexample)."""
    if lo > hi: return
    t = m - d; u = N + d - 1
    E = C(m - 1) + N + lam
    if d >= 4 and E - hi > gir(u + 1, d + 1): return
    b = E - hi - u
    h_ = (t - 1) // 2
    indep = d >= 2 or lo > C(t - h_) + 2 * h_
    if indep:
        L = u
        while L and C(u) - C(L) + L < E - hi: L -= 1
        b = E - hi - L
        if MINDEG[0]: b = max(b, (E - hi + 1) // 2)      # b >= l and b + l >= E - s
    if b > C(u) or b > Lcap(u, m, hi - t): return
    def cP(v, F):
        c = _capP0(v, F)
        return min(c, Lcap(v, m, hi - t))
    small = {i for i in range(3, t) if lo > P(t, i)} | {0, t}
    fu = {m - i for i in small if m - i >= 3} | set(range(3, d + 1))
    fs = set()
    for _ in range(4 * m):
        if lo > _capP0(t, fs) or b > cP(u, fu): return
        nsmall = {i for i in range(3, t) if i not in fs and lo > _capP0(t, fs | {i})} | {0, t}
        nbig = {i for i in range(3, min(u, m - 1) + 1) if i not in fu and b > cP(u, fu | {i})} | {0}
        nfu = {m - i for i in nsmall if m - i >= 3} | set(range(3, d + 1))
        nfs = {m - i for i in nbig if m - i >= 3}
        if nfu <= fu and nfs <= fs: break
        fu |= nfu; fs |= nfs
    if d <= 3 or True:
        if q4.nopath(t, C(t) - lo, 2 - d) and q4.nopath(t, C(t) - lo, 3 - d):
            base = E - hi - u; cu = cP(u, fu)
            wmin = (u + 1) // 2 if MINDEG[0] else 0      # disjoint non-empty neighbourhoods outside T
            if all(base > cP(w, fu) or base + w > cu for w in range(wmin, u + 1)): return
    if lo == hi:
        out.append((lo, b, frozenset(fu), sorted(fs))); return
    mid = (lo + hi) // 2
    emtest(m, N, lam, d, lo, mid, out); emtest(m, N, lam, d, mid + 1, hi, out)

def decide(m, N, lam, verbose=False):
    """True if no m-core-free graph on m-1+N vertices has >= C(m-1)+N+lam edges.
    S = core of order < m maximising h = e(S)-|S|, ties by largest order.  Then no core containing S has
    order in [|S|+1, m] (it would have excess >= h and larger order), which is the fat-mode hypothesis of
    q4.test; every core of order t' has at most t'+h edges (t'+h-1 if t' > |S|)."""
    reset(); HCAP[0] = None
    q4.ok4m.clear(); q4.ok4p.clear()
    E = C(m - 1) + N + lam; n = m - 1 + N
    if not (E > 2 * n - 4 and n < M(m + 1)):
        if not E > gir(n, m + 1): return False
    out = []
    for d in range(1, m - 2):
        t = m - d; u = N + d - 1
        hi = C(t)
        if d <= 2 and nearcomplete_ok(m, N, lam, d): hi = C(t) - (2 * t - 7) - 1
        HCAP[0] = None
        sv = []
        emtest(m, N, lam, d, t, hi, sv)
        for x in sv:
            s_, b, fu = x[0], x[1], x[2]
            h = s_ - t
            HCAP[0] = (m, h); X.MEMO.clear(); X.ALLOWED.clear(); X.TRACE.clear()
            for t2 in range(3, m): X.ALLOWED[t2] = range(t2, t2 + h + (t2 <= t))
            if b > capP(u, fu): continue
            X.ALL = False
            if X.excl(u, b, m, fu): continue
            out.append((t, s_, b, sorted(z for z in fu if z <= u), x[3], [tr for tr in X.TRACE[:3]]))
            if not verbose: HCAP[0] = None; return False
    HCAP[0] = None
    if verbose:
        for o in out[:14]: print('   survivor: core order %d, %d edges; rest >= %d edges avoiding %s; core avoids %s' % o[:5]); 
    return not out

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'cell':
        m, N, lam = map(int, a[1:4])
        print('m=%d N=%d lam=%d excluded: %s' % (m, N, lam, decide(m, N, lam, True)))
    if a[0] == 'stage':
        j = int(a[1]); lo, hi = int(a[2]), int(a[3])
        Hj = {5: H5, 6: H6}[j]
        for k in range(lo, hi + 1):
            m = k + 2; N = Hj(k) - 1
            print('stage %d  k=%d m=%d N=H_%d-1=%d lam=%d: excluded %s' % (j, k, m, j, N, j, decide(m, N, j, True)), flush=True)
    if a[0] == 'run':
        # stage 5, then stage 6 using the stage-5 certificates at smaller orders.
        # REPORT3 (14): stage 5 for r >= 23 (k >= 21), including the jump value; stage 6 for r >= 30.
        base5 = set(range(23, 600))
        cert5 = []
        for k in range(7, 21):
            m = k + 2
            OK5M.clear(); OK5M.update(x for x in cert5 if x < m)
            r = decide(m, H5(k) - 1, 5)
            if r: cert5.append(m)
            print('stage 5  k=%2d m=%2d N=H_5-1=%2d lam=5: %s' % (k, m, H5(k) - 1, 'EXCLUDED  => Q_5 = H_5 = %d' % H5(k) if r else 'not excluded'), flush=True)
        print('stage 5 certified k:', [m - 2 for m in cert5])
        UB6 = {7: 18, 10: 27, 14: 38}        # best known constructions where none exists at H_6 (REPORT3 section 8.2)
        res6 = {}
        for k in range(7, 28):
            m = k + 2
            OK5M.clear(); OK5M.update(x for x in cert5 if x < m); OK5M.update(x for x in base5 if x < m)
            OK5P.clear(); OK5P.update(x for x in base5 if x < m)
            ub = UB6.get(k, H6(k))
            # largest N < ub that is excluded with lam = 6, scanning down from ub-1
            best = None
            for N in range(ub - 1, H6(k) - 2, -1):
                if decide(m, N, 6): best = N; break
            lo = best + 1 if best is not None else None
            res6[k] = (lo, ub)
            print('stage 6  k=%2d m=%2d H_6=%2d  construction at %2d;  saving<=5 proved up to N=%s  => %s' % (k, m, H6(k), ub, best,
                  ('Q_6 = %d' % ub if lo == ub else ('Q_6 in [%s, %d]' % (lo, ub) if lo else 'no exclusion at N=%d' % (H6(k) - 1)))), flush=True)
