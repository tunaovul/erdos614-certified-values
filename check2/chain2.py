#!/usr/bin/env python3
"""chain2.py m nmax: computes ex*(n,m) for n=m..nmax with gen (mode 0), each run using only
upper bounds U_j proved by earlier runs of this chain (U_j = C(j,2) for j < m)."""
import subprocess, sys, time, os
m, nmax = int(sys.argv[1]), int(sys.argv[2])
here = os.path.dirname(os.path.abspath(__file__))
U = {j: j*(j-1)//2 for j in range(1, m)}
for n in range(m, nmax+1):
    E = U[n-1] + 1
    t = time.time()
    out = subprocess.run([os.path.join(here, 'gen'), str(n), str(m), str(E)] + [str(U[j]) for j in range(1, n)] + ['0'],
                         capture_output=True, text=True).stdout
    open(os.path.join(here, 'logs', f'm{m}_n{n}.log'), 'w').write(out)
    res = [l for l in out.splitlines() if l.startswith('RESULT')][0]
    assert 'max_edges=' in res, res
    U[n] = int(res.split('=')[1])
    print(f'm={m} n={n} ex*={U[n]} ({time.time()-t:.1f}s)', flush=True)
