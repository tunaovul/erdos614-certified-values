"""Episode 2, obstruction (a): chain with D0 = 2 where the next core is forced by the recursive
host exclusion (a host avoiding the orders m-2, m-1, m cannot have that many edges)."""
import sys
import excl as X
import q4
from excl import C, H4
def mm(ra, da, rb, db):
    x = min(ra, rb)
    if da >= 2: x = min(x, rb // 2)
    if db >= 2: x = min(x, ra // 2)
    return x
def Lb(E0, u):
    L = u
    while L and C(u) - C(L) + L < E0: L -= 1
    return E0 - L
def chain(m, lamoff=0, D0=2, verbose=True):
    k = m - 2; N = H4(k) - 1; lam = 4 + lamoff; E = C(m - 1) + N + lam; n = m - 1 + N
    F = frozenset(range(m - D0, m + 1)); rng = range(m - D0, m)
    ok = True
    for r1 in rng:
        d1 = m - r1; u1 = n - r1
        b1 = Lb(E - r1, u1) if d1 >= 2 else E - r1 - u1
        X.TRACE.clear()
        f1 = X.excl(u1, b1, m, F)
        if verbose: print(' r1=%d: host (%d vertices, >=%d edges) avoiding %s excluded: %s' % (r1, u1, b1, sorted(F), f1))
        if not f1:
            ok = False
            for tr in X.TRACE[:6]: print('     survivor', tr[:-1], tr[-1])
            continue
        for r2 in range(m - D0, r1 + 1):
            d2 = m - r2; u2 = u1 - r2; m12 = mm(r1, d1, r2, d2)
            b2 = E - r1 - r2 - m12 - 2 * u2
            X.TRACE.clear()
            f2 = X.excl(u2, b2, m, F)
            if verbose: print('   r2=%d: host (%d, >=%d) excluded: %s' % (r2, u2, b2, f2))
            if not f2:
                ok = False
                for tr in X.TRACE[:6]: print('     survivor', tr[:-1], tr[-1])
                continue
            for r3 in range(m - D0, min(r1, u2) + 1):
                d3 = m - r3; w = u2 - r3
                c1 = (d1 == 1) + (d2 == 1) + (d3 == 1); c2 = 3 - c1
                tot = r1 + r2 + r3 + m12 + mm(r1, d1, r3, d3) + mm(r2, d2, r3, d3) + C(w) + c1 * w + max(c2 * l - C(l) for l in range(w + 1))
                if not tot < E:
                    ok = False; print('     final count fails', r1, r2, r3, tot, E)
    return ok
def knowledge(m, lamoff=0, D0=2, dmax=9):
    """Possible edge counts of ANY core of order t = m-d in H, d = 1..dmax.
    d <= D0: Z(d) must be clean (episode-1 fat-mode test), so only t (2-regular) is possible.
    d > D0: a core S of order t with s edges such that s + (t'-t) > max ALLOWED[t'] for every
    t < t' <= m-1 lies in no core of order in [t+1, m] (a core containing S of order t' has at
    least s + (t'-t) edges), so the fat-mode test applies to it.  Smaller s stay allowed."""
    from collections import Counter
    k = m - 2; N = H4(k) - 1; lam = 4 + lamoff
    out = {}
    for d in range(1, min(dmax, m - 4) + 1):
        t = m - d
        smin = max([t + 1] + [max(out[m - e]) - (d - e) + 1 for e in range(1, d)])
        hi = C(t) - (2 * t - 7) - 1 if (d <= 2 and lamoff >= 0) else C(t)
        s0 = len(q4.SURV)
        q4.test(m, N, lam, d, smin, hi, Counter(), False)
        sv = [x[3] for x in q4.SURV[s0:]]
        if d <= D0 and (sv or smin != t + 1): return None      # Z(d) not clean
        out[t] = list(range(t, min(smin, C(t) + 1))) + sv
    return out
if __name__ == '__main__':
    m = int(sys.argv[1]); lamoff = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    q4.ok4m.update(x for x in X.CERT if x < m)
    X.ALL = True
    D0 = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    kn = knowledge(m, lamoff, D0)
    if kn is None: print('m=%d: Z(1..%d) not clean, chain not applicable' % (m, D0)); sys.exit()
    X.ALLOWED.update(kn)
    if D0 == 0:
        k = m - 2; N = H4(k) - 1; E = C(m - 1) + N + 4 + lamoff
        r = X.excl(m - 1 + N, E, m, frozenset([m]), top=(lamoff == 0))
        print('allowed edge counts:', X.ALLOWED)
        print('m=%d direct recursion: %s %s' % (m, r, dict(X.STAT)))
        if len(sys.argv) > 4: print('\n'.join(X.LOG))
        seen = set()
        for tr in X.TRACE:
            key = tuple(x[:2] for x in tr)
            if key in seen: continue
            seen.add(key); print('  survivor path (t,s,b>=):', tr[:-1], tr[-1][:3], 'fs', list(tr[-1][3]), 'fu', list(tr[-1][4]))
            if len(seen) > 25: break
        sys.exit()
    # first core: a maximum-order core below m has order >= m-D0 (episode-1 maximum-order mode)
    from collections import Counter
    k = m - 2; N = H4(k) - 1; s0 = len(q4.SURV)
    for d in range(D0 + 1, m - 2): q4.test(m, N, 4 + lamoff, d, m - d, C(m - d), Counter(), True)
    assert len(q4.SURV) == s0, q4.SURV[s0:]
    print('maximum-order cores of order below m-%d excluded' % D0)
    print('allowed edge counts:', {t: (v if len(v) < 12 else '%d..%d and %s' % (v[0], v[0] + [i for i in range(len(v)) if v[i] != v[0] + i][0] - 1 if any(v[i] != v[0] + i for i in range(len(v))) else v[-1], [x for i, x in enumerate(v) if x != v[0] + i])) for t, v in X.ALLOWED.items()})
    print('m=%d chain with D0=2: %s  %s' % (m, chain(m, lamoff), dict(X.STAT)))
