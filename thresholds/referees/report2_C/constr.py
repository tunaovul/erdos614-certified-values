# Independent check of section 7.1 constructions (referee C).
import sys, itertools, math
EXTRA = {0: [[0,0,0],[0,0,0],[0,0,0]], 1: [[1,0,0],[0,1,0],[0,0,1]],
         2: [[2,1,0],[1,1,0],[0,0,1]], 3: [[0,1,1],[1,1,1],[1,1,1]]}
def H4(k): return -((-9*k)//4) - 3 + (1 if k % 4 == 3 else 0)
def subdivision(k):
    a, r = divmod(k, 4)
    L = [[a + EXTRA[r][i][j] for j in range(3)] for i in range(3)]
    adj = {v: set() for v in range(6)}
    paths = {}
    nxt = 6
    for i in range(3):
        for j in range(3):
            assert L[i][j] >= 1
            prev = i; inner = []
            for _ in range(L[i][j] - 1):
                adj[nxt] = set(); adj[prev].add(nxt); adj[nxt].add(prev); inner.append(nxt); prev = nxt; nxt += 1
            adj[prev].add(3 + j); adj[3 + j].add(prev)
            paths[(i, j)] = inner
    return L, adj, paths
def closure(adj, req, allowed):
    # maximal subset K of allowed with deg_K(v) >= req[v]
    K = set(allowed); ch = True
    while ch:
        ch = False
        for v in list(K):
            if len(adj[v] & K) < req[v]:
                K.discard(v); ch = True
    return K
def all_relaxed(adj, req):
    # all nonempty S with deg_S(v) >= req[v] for all v in S
    out = []
    def rec(IN, allowed):
        K = closure(adj, req, allowed)
        if not IN <= K or not K: return
        rest = K - IN
        if not rest:
            out.append(frozenset(K)); return
        v = min(rest)
        rec(IN | {v}, K)
        rec(IN, K - {v})
    rec(set(), set(adj))
    return out
def core_orders_bridge(k, attach):
    m = k + 2
    L, adj, paths = subdivision(k)
    req = {v: 2 for v in adj}
    strict = all_relaxed(adj, req)
    req[attach] = 1
    relaxed = all_relaxed(adj, req)
    orders = set(range(3, m))            # clique only
    orders |= {len(P) for P in strict}   # subdivision only
    for P in relaxed:
        needs_bridge = attach in P and len(adj[attach] & P) < 2
        # clique part: c0 (bridge end) + j others. Without bridge use: any >=3 clique vertices.
        # With bridge used (c0 in): c0 needs j>=1, others need j>=2 => size>=3 as well.
        for c in range(3, m):
            orders.add(len(P) + c)
        if needs_bridge:
            pass  # P alone is not a core; only counted with clique part above
    return orders, len(adj), sum(len(s) for s in adj.values()) // 2, L, len(strict), len(relaxed)
def core_orders_ident(k, z):
    # z (vertex of subdivision) identified with a clique vertex of K_{m-1}
    m = k + 2
    L, adj, paths = subdivision(k)
    req = {v: 2 for v in adj}
    strict = all_relaxed(adj, req)
    req[z] = 0
    relaxed = all_relaxed(adj, req)
    orders = set(range(3, m))
    orders |= {len(P) for P in strict}
    for P in relaxed:
        if z in P:
            dz = len(adj[z] & P)
            # j other clique vertices: each needs j>=2 if j>0; z needs dz + j >= 2
            for j in range(0, m - 1):
                if j == 1: continue
                if j == 0 and dz < 2: continue
                if dz + j < 2: continue
                if len(P) == 1 and j == 0: continue
                orders.add(len(P) + j)
        else:
            # P strict core avoiding z; clique part without z: >=3, at most m-2; (with z handled above)
            for c in range(3, m - 1):
                orders.add(len(P) + c)
    return orders, len(adj), sum(len(s) for s in adj.values()) // 2, L
def dump(k, mode, v, fname):
    m = k + 2
    L, adj, paths = subdivision(k)
    edges = set()
    for x in adj:
        for y in adj[x]:
            if x < y: edges.add((x, y))
    N0 = len(adj)
    if mode == 'bridge':
        cl = list(range(N0, N0 + m - 1)); edges.add((v, cl[0]))
        n = N0 + m - 1
    else:
        cl = [v] + list(range(N0, N0 + m - 2)); n = N0 + m - 2
    for x, y in itertools.combinations(cl, 2): edges.add((min(x, y), max(x, y)))
    with open(fname, 'w') as f:
        f.write(f"{n} {len(edges)}\n")
        for x, y in sorted(edges): f.write(f"{x} {y}\n")
    return n, len(edges)
if __name__ == '__main__':
    if sys.argv[1] == 'check':
        ok = True
        for k in range(7, int(sys.argv[2]) + 1):
            m = k + 2; r = k % 4
            L, adj, paths = subdivision(k)
            W = sum(map(sum, L)); N0 = len(adj)
            assert N0 == W - 3
            if r != 2:
                bad = []
                for attach in adj:
                    orders, nv, ne, _, ns, nr = core_orders_bridge(k, attach)
                    if m in orders: bad.append(attach)
                N = N0; e = math.comb(m - 1, 2) + W + 1
                saving = e - math.comb(m - 1, 2) - N
                print(f"k={k} r={r} W={W} N={N} H4={H4(k)} saving={saving} strict_cores={ns} attach_choices={len(adj)} bad_attach={bad} "
                      f"strict_orders={sorted({len(P) for P in all_relaxed(adj,{v:2 for v in adj})})[:6]}")
                ok &= (N == H4(k) and saving == 4 and not bad)
            else:
                inner = paths[(0, 0)]
                bad = []; badall = []
                for z in adj:
                    orders, nv, ne, _ = core_orders_ident(k, z)
                    if m in orders:
                        badall.append(z)
                        if z in inner: bad.append(z)
                N = N0 - 1; e = math.comb(m - 1, 2) + W
                saving = e - math.comb(m - 1, 2) - N
                # also: what if we simply bridge (N = N0 = H4+1)?
                print(f"k={k} r={r} W={W} N={N} H4={H4(k)} saving={saving} inner_z={len(inner)} bad_inner_z={bad} "
                      f"all_bad_z_count={len(badall)} of {len(adj)}")
                ok &= (N == H4(k) and saving == 4 and not bad)
        print("ALL OK" if ok else "FAILURE")
    else:
        k = int(sys.argv[2]); mode = sys.argv[3]; v = int(sys.argv[4])
        print(dump(k, mode, v, sys.argv[5]))
