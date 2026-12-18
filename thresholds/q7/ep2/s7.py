"""Small m: stage-7 cells with the engine of q56/s56.py (imported unchanged).
Run-time replacements (all valid bounds): rank-7 order H_7 (../PROOF.md section 1), rank r>=8 by path deletion,
P with REPORT3 stages 5, 6 and the UNREFEREED q56 certificates (see s7_inputs.py for what depends on them), and the shrink lemma (PROOF.md section 1) for d <= 2.
Usage: python3 -B s7.py k_lo k_hi"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'q56'))
from functools import lru_cache
import s56 as S
from s56 import C, M, H4, H5, H6, q4, X
sys.path.insert(0, HERE)
from shrink import shrink_girth, wr, h7 as H7

def ord_rank(r, g): return wr(r, g) - r + 1          # order needed for rank r at girth g >= 7 (r >= 7)

_min0 = S.minorder
def minorder(beta, g, designated=False):
    if beta <= 6: return _min0(beta, g, designated)
    if beta == 7: return H7(g) + (1 if designated else 0)
    return ord_rank(min(beta, 400), g)
S.minorder = minorder

_gir0 = S.gir
@lru_cache(None)
def gir(v, g):
    c = _gir0(v, g)
    if g >= 7 and v >= g:
        r = 7
        while r <= 400:
            if v < ord_rank(r, g): c = min(c, v + r - 2); break
            r += 1
    return c
S.gir = gir; X.gir = gir; q4.gir = gir

USE_SHRINK = [True]
_em0 = S.emtest
def emtest(m, N, lam, d, lo, hi, out):
    if lo > hi: return
    if USE_SHRINK[0] and d <= 2:
        t = m - d; u = N + d - 1; E = C(m - 1) + N + lam
        g = shrink_girth(m, t, C(t) - lo)
        if g >= 3 and E - hi > gir(u + 1, g): return
        if lo < hi:
            mid = (lo + hi) // 2
            emtest(m, N, lam, d, lo, mid, out); emtest(m, N, lam, d, mid + 1, hi, out); return
    if d <= 2 and lo == hi or d > 2: _em0(m, N, lam, d, lo, hi, out)
S.emtest = emtest

def setup(m, cert7m, cert7p):
    S.OK4P.clear(); S.OK4P.update(range(9, m))
    S.OK5M.clear(); S.OK5M.update(range(16, m))           # q56: k = 14..20 ; REPORT3: k >= 21
    S.OK5P.clear(); S.OK5P.update(range(23, m))
    S.OK6M.clear(); S.OK6M.update(x for x in [20] + list(range(22, 700)) if x < m)   # q56: k = 18, 20..27 ; REPORT3: k >= 28
    S.EXTRA.clear()
    for r in range(30, m):                                 # REPORT3 stage-6 jump value
        S.EXTRA[r - 1 + H6(r - 2), r] = C(r - 1) + H6(r - 2) + 6
    for r in cert7m:
        if r < m:
            for N in range(H6(r - 2) + 1, H7(r - 2)): S.EXTRA[r - 1 + N, r] = C(r - 1) + N + 6
    for r in cert7p:
        if r < m: S.EXTRA[r - 1 + H7(r - 2), r] = C(r - 1) + H7(r - 2) + 7

_dec0 = S.decide
if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    cm, cp = [], []
    for k in range(lo, hi + 1):
        m = k + 2
        setup(m, cm, cp)
        a = S.decide(m, H7(k) - 1, 7, True)
        if a: cm.append(m)
        setup(m, cm, cp)
        b = a and S.decide(m, H7(k), 8, True)
        if b: cp.append(m)
        print('stage 7  k=%d m=%d H_7=%d : saving<=6 at N=H_7-1: %s ; saving<=7 at N=H_7: %s' % (k, m, H7(k), a, b if a else 'not tried'), flush=True)
    print('certified pre-jump k:', [x - 2 for x in cm]); print('certified jump k:', [x - 2 for x in cp])
