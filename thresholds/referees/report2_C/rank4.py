# Independent check of (5) at rank 4 and of (11): enumerate ALL suppressed multigraphs (loops, parallel edges allowed),
# connected, min degree >= 3, cycle rank b <= 4, and optimise integer path lengths under girth >= k by ILP.
import itertools, sys, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
def gen(V, E):
    pairs = [(i, j) for i in range(V) for j in range(i, V)]
    cap = 2*E - 3*(V-1)
    out = set()
    def rec(idx, left, deg, cur):
        if left == 0:
            if min(deg) < 3: return
            # connectivity
            comp = list(range(V))
            def f(x):
                while comp[x] != x: x = comp[x]
                return x
            for (i, j) in cur: comp[f(i)] = f(j)
            if len({f(x) for x in range(V)}) > 1: return
            best = min(tuple(sorted((min(p[i], p[j]), max(p[i], p[j])) for i, j in cur)) for p in itertools.permutations(range(V)))
            out.add(best); return
        if idx == len(pairs): return
        i, j = pairs[idx]
        # use c copies of this pair
        c = 0
        while True:
            rec(idx+1, left-c, deg, cur)
            c += 1
            if c > left: break
            deg[i] += 1; deg[j] += 1; cur.append((i, j))
            if max(deg[i], deg[j]) > cap: break
        # undo
        while cur and cur[-1] == (i, j) and c > 0:
            cur.pop(); deg[i] -= 1; deg[j] -= 1; c -= 1
    rec(0, E, [0]*V, [])
    return sorted(out)
def cycles(V, edges):
    E = len(edges); res = []
    for mask in range(1, 1 << E):
        sub = [edges[i] for i in range(E) if mask >> i & 1]
        deg = {}
        for i, j in sub:
            deg[i] = deg.get(i, 0) + 1; deg[j] = deg.get(j, 0) + 1
        if any(d != 2 for d in deg.values()): continue
        vs = list(deg); comp = {v: v for v in vs}
        def f(x):
            while comp[x] != x: x = comp[x]
            return x
        for i, j in sub: comp[f(i)] = f(j)
        if len({f(v) for v in vs}) != 1: continue
        res.append((mask, set(vs)))
    return res
def opt(V, edges, cyc, k, des=None):
    E = len(edges); A = []; lo = []
    for mask, vs in cyc:
        A.append([mask >> i & 1 for i in range(E)])
        need = k
        if des is not None:
            kind, x = des
            if kind == 'v' and x in vs: need = k+1
            if kind == 'e' and mask >> x & 1: need = k+1
        lo.append(need)
    lb = np.ones(E)
    if des is not None and des[0] == 'e': lb[des[1]] = 2
    r = milp(c=np.ones(E), constraints=LinearConstraint(np.array(A), lo, np.inf), integrality=np.ones(E), bounds=Bounds(lb, np.inf))
    return int(round(r.fun)) - E + V
def H4(k): return -((-9*k)//4) - 3 + (k % 4 == 3)
fam = {}
for b in (2, 3, 4):
    fam[b] = []
    for V in range(1, 2*(b-1)+1):
        for g in gen(V, V+b-1):
            fam[b].append((V, list(g), cycles(V, list(g))))
    print("rank", b, "connected suppressed multigraphs:", len(fam[b]), file=sys.stderr)
K = range(7, int(sys.argv[1])+1)
bad = 0
for k in K:
    f = {1: k}; fd = {1: k+1}; arg = {}
    for b in (2, 3, 4):
        vals = [(opt(V, g, c, k), V, g) for V, g, c in fam[b]]
        f[b] = min(v[0] for v in vals)
        if b == 4: arg[k] = sorted({(V, tuple(g)) for o, V, g in vals if o == f[b]})
        fd[b] = min(opt(V, g, c, k, d) for V, g, c in fam[b] for d in [('v', x) for x in range(V)] + [('e', x) for x in range(len(g))])
    parts = [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
    plain = min(sum(f[x] for x in p) for p in parts)
    des = min(min(sum(f[x] for x in p) + 1, min(sum(f[x] for x in p) - f[y] + fd[y] for y in set(p))) for p in parts)
    A2, A3, A4 = -((-3*k)//2) - 1, 2*k-2, -((-9*k)//4) - 3
    ok = (f[2] >= A2 and f[3] >= A3 and plain >= A4 and des >= H4(k)+1 and fd[2] >= A2+1 and fd[3] >= A3+1)
    bad += not ok
    print(f"k={k}: min order rank2={f[2]} (A2={A2}) rank3={f[3]} (A3={A3}) rank>=4={plain} (A4={A4}, H4={H4(k)}) | designated: rank2={fd[2]} rank3={fd[3]} rank4={des} (H4+1={H4(k)+1}) {'OK' if ok else 'VIOLATION'} conn4 extremal: {len(arg[k])} graphs, K33-only={all(V==6 and len(set(g))==9 and all(i<3<=j for i,j in g) for V,g in arg[k])}")
print("violations:", bad)
