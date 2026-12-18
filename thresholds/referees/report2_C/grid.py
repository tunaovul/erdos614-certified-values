# Check the 3x3 weight inequality behind (11), two independent ways.
import itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
def claim(k): return -((-9*k)//4) + (1 if k % 4 == 3 else 0)
QUADS = [((r1,r2),(c1,c2)) for r1,r2 in itertools.combinations(range(3),2) for c1,c2 in itertools.combinations(range(3),2)]
def solve(k, special=None, lb=0):
    A = []; lo = []
    for (r1,r2),(c1,c2) in QUADS:
        row = [0]*9
        cells = [(r1,c1),(r1,c2),(r2,c1),(r2,c2)]
        for (r,c) in cells: row[3*r+c] = 1
        A.append(row)
        need = k
        if special == 'path' and (0,0) in cells: need = k+1
        if special == 'branch' and 0 in (r1,r2): need = k+1      # branch vertex = row 0: all cycles through it
        lo.append(need)
    res = milp(c=np.ones(9), constraints=LinearConstraint(np.array(A), lo, np.inf), integrality=np.ones(9), bounds=Bounds(lb, np.inf))
    return int(round(res.fun)), np.round(res.x).astype(int).reshape(3,3)
# Method 2: exact parametrisation by the nine 2x2 sums S_ij = k + e_ij (omit row i, col j):
#   x_ij = S_ij - T + R_i + C_j, R_i = T - sum_j S_ij / 2, C_j = T - sum_i S_ij / 2, 4T = sum S.
def exists_with_total(k, T, lb=0, special=None):
    exc = 4*T - 9*k
    if exc < 0: return False
    def comps(total, parts):
        if parts == 1: yield (total,); return
        for a in range(total+1):
            for rest in comps(total-a, parts-1): yield (a,)+rest
    for e in comps(exc, 9):
        S = [[k+e[3*i+j] for j in range(3)] for i in range(3)]
        rs = [sum(S[i]) for i in range(3)]; cs = [sum(S[i][j] for i in range(3)) for j in range(3)]
        if any(v % 2 for v in rs+cs): continue
        R = [T - v//2 for v in rs]; C = [T - v//2 for v in cs]
        x = [[S[i][j]-T+R[i]+C[j] for j in range(3)] for i in range(3)]
        if min(min(r) for r in x) < lb: continue
        # sanity
        assert sum(map(sum,x)) == T
        okv = True
        for (r1,r2),(c1,c2) in QUADS:
            s = x[r1][c1]+x[r1][c2]+x[r2][c1]+x[r2][c2]
            need = k + (1 if special=='path' and r1==0 and c1==0 else 0)
            if s < need: okv = False
        if okv: return x
    return False
bad = 0
for k in range(7, 61):
    c = claim(k)
    w0,_ = solve(k); w1,_ = solve(k, lb=1); wp,xp = solve(k,'path',1); wb,_ = solve(k,'branch',1)
    m2 = next(T for T in range(c-2, c+4) if exists_with_total(k, T, 0))
    m2p = next(T for T in range(c-2, c+5) if exists_with_total(k, T, 1, 'path'))
    flag = '' if (w0 == c == m2 and w1 == c and wp >= c+1 and wb >= c+1 and m2p == wp) else '  <-- MISMATCH'
    if flag: bad += 1
    print(f"k={k:2d} claim={c} milp(nonneg)={w0} milp(pos)={w1} enum={m2} designated-path: milp={wp} enum={m2p} (claim+1={c+1}) branch={wb}{flag}")
print("mismatches:", bad)
