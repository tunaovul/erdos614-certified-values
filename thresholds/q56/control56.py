"""Controls (see the note at the top of s56.py: its own results are not claimed).  Controls for s56.decide (excess-maximal core + host recursion).
(1) every exact table cell X(n,m) (n > m, m >= 5): the cell with lambda = saving must NOT be excluded; count how often saving+1 is excluded.
(2) stage 5, k = 14..20: lambda = 4 at H_5 - 1 and lambda = 5 at H_5 (both exist by construction) must NOT be excluded."""
import s56
from s56 import *
bad = n1 = tight = 0
for (n, m), x in sorted(q4.exact.items()):
    if m < 5 or n <= m: continue
    N = n - m + 1; lam = x - C(m - 1) - N
    n1 += 1
    if s56.decide(m, N, lam): bad += 1; print('WRONG exclusion at cell', n, m, x)
    if s56.decide(m, N, lam + 1): tight += 1
print('table cells: %d tested, %d wrong exclusions, %d tight (X+1 excluded by decide alone)' % (n1, bad, tight))
for k in range(14, 21):
    m = k + 2
    a = s56.decide(m, H5(k) - 1, 4); b = s56.decide(m, H5(k), 5)
    print('k=%d: lambda=4 at H5-1 excluded %s (must be False); lambda=5 at H5 excluded %s (must be False)' % (k, a, b))
    if a or b: bad += 1
print('total wrong exclusions:', bad)
