"""Shrink lemma (PROOF.md section 1) and general rank bounds.  Pure functions, no imports from the other folders."""
from functools import lru_cache
def C(v): return v * (v - 1) // 2
def h7(k): return (10 * k + 2) // 3 - 6 + k % 2
@lru_cache(None)
def wr(r, g):
    if r == 7: return h7(g) + 6
    w = wr(r - 1, g)
    return -(-3 * (r - 1) * w // (3 * (r - 1) - 1))
def Ffail(i, mu):
    best = 10 ** 18
    for y in range(0, (mu if mu == 2 else 0) + 1):
        x0 = max(0, -(-(i - mu - y) // 2))
        for x in range(x0, i - mu + 1):
            best = min(best, x * (i - 3) + y * (i - 2) - C(x + y))
    return best
@lru_cache(None)
def Fmin(i): return min(Ffail(i, mu) for mu in (0, 1, 2))
@lru_cache(None)
def r0(t, p):
    i = t
    while i >= 4 and Fmin(i) > p: i -= 1
    return i
def shrink_girth(m, t, p): return m - r0(t, p) + 1
