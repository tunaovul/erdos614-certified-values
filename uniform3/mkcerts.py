#!/usr/bin/env python3
"""mkcerts.py m dir: lower-bound graphs for BAND(m,t) (K_{m-1} + t+1 pendant vertices) and BDRY(m)
(K_{m-1} + C_{m-2} + one bridge), in the format of exact/certs (verified by exact/verify.py and check2/verify2.py)."""
import sys, os
m = int(sys.argv[1]); d = sys.argv[2]; os.makedirs(d, exist_ok=True)
K = [(i, j) for i in range(m-1) for j in range(i+1, m-1)]
def w(n, E):
    open(os.path.join(d, f'H_n{n}_m{m}_e{len(E)}.txt'), 'w').write(f'WITNESS n={n} m={m} edges={len(E)} : ' + ' '.join(f'{a}-{b}' for a, b in E) + '\n')
for t in range(1, m-3): w(m+t, K + [(i % (m-1), m-1+i) for i in range(t+1)])
c = list(range(m-1, 2*m-3)); w(2*m-3, K + [(c[i], c[(i+1) % len(c)]) for i in range(len(c))] + [(0, c[0])])
