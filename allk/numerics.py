"""Numeric side conditions of the induction step (PROOF_ALL_K.md, Sections 7-9), checked for m0 <= m <= M.
ex*(N,r) inside the band is C(r-1,2)+N-r+1 (r <= N <= 2r-4); boundary C(r,2) at N = 2r-3."""
import sys
from math import comb, isqrt
def band(N, r):            # ex*(N,r) for r <= N <= 2r-4 (induction hypothesis)
    assert r <= N <= 2*r-4
    return comb(r-1, 2) + N - r + 1
def hi_dense(N, e):
    """largest h such that a graph on N vertices with e > N^2/4 edges is guaranteed an r-core for all 3<=r<=h"""
    assert 4*e > N*N and N >= 7
    h = (N+3)//2           # Mantel, C4, averaging from BDRY(r): all r with 2r-3 <= N
    while h+1 <= N and e > band(N, h+1):
        h += 1
    return h
def check(m):
    bad = []
    # averaging constants: C(N,2)*C(r,2)/C(2r-3,2) <= N^2/4 for r>=5, and C4 bound <= N^2/4 for N >= 6
    for N in (m-1, m-2):
        for r in range(5, (N+3)//2+1):
            if 4*comb(N,2)*comb(r,2) > N*N*comb(2*r-3,2): bad.append(('avg', N, r))
    # ---- band step, case Sp: e_S <= (m-1)^2/4, N_U = t+1 <= m-3
    E0 = -(-((m-1)*(m-3)+4)//4)        # e_U >= C(m-1,2)+1-(m-1)^2/4 = (m-1)(m-3)/4+1, rounded up
    for NU in range(7, m-2):
        if comb(NU, 2) < E0: continue
        if 4*E0 <= NU*NU: bad.append(('dense', NU)); continue
        h = hi_dense(NU, E0)
        l = m-1-h
        if not (2*l <= m-3 and l+1 <= m-3 and m-1-l >= 5 and l >= 0): bad.append(('bandSp', NU, h, l))
        if h+1 <= NU and not (NU <= 2*(h+1)-4): bad.append(('bandvalid', NU, h))
    # NU < 7 must be impossible
    for NU in range(1, 7):
        if comb(NU,2) >= E0: bad.append(('smallNU', NU))
    # ---- boundary step, case D: e_S > (m-1)^2/4, N_S = m-1
    eS = (m-1)*(m-1)//4 + 1
    h = hi_dense(m-1, eS); l = m-1-h
    if not (2*l <= m-3 and h >= (m+3)/2): bad.append(('bdryD', h, l))
    # ---- boundary step, case Sp: N_U = m-2, e_U >= C(m-1,2)+2-(m-1)^2/4
    E1 = -(-(4*comb(m-1,2)+8-(m-1)*(m-1))//4)
    NU = m-2
    if 4*E1 <= NU*NU: bad.append(('dense2',))
    else:
        h = hi_dense(NU, E1); l = m-1-h
        if not (2*l <= m-3 and l+1 <= m-3 and m-1-l >= 5 and h+1 <= NU and NU <= 2*(h+1)-4 and h+1 >= (m+3)/2 - 1):
            bad.append(('bdrySp', h, l))
    # ---- final inequalities
    for q in range(3, (m-3)//2+1):
        if not q*(m-q-1) > m-3: bad.append(('ineq', q))
    for q in range(3, m-1):
        if not q*(m-q+1) > 2*m-3: bad.append(('ineqb', q))
    # Lemma 9' needs m >= 9 ; growth lemma needs 2(m-4) > m-4 and m-3 > m-4
    if m < 9: bad.append(('lemma9',))
    return bad
if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    first_ok = None
    for m in range(lo, hi+1):
        b = check(m)
        if b: print(m, b[:6]); first_ok = None
        elif first_ok is None: first_ok = m
    print('all side conditions hold for every m in [%s, %d]' % (first_ok, hi))
