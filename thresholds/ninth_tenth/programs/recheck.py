# Row-by-row recheck of the Q_9 / Q_10 certificates with the corrected small-set bound.
# Run from the root of the repository:  python3 -I thresholds/ninth_tenth/programs/recheck.py [fixed|plain] > thresholds/ninth_tenth/programs/recheck[_plain].out
# The original (pre-repair) short.out is thresholds/ninth_tenth/programs/short_prerepair.out, written by prerepair.py.
#   fixed: v = floor(128(T-1)/59)   (the corrected bound used in cap())
#   plain: v = floor((128T-1)/59)   (59/128 without the integer rounding; sensitivity only)
import sys
mode = sys.argv[1] if len(sys.argv) > 1 else 'fixed'
SC = open("thresholds/ninth_tenth/programs/smallcap.py").read()
SH = open("thresholds/ninth_tenth/programs/short.py").read()
assert SC.count('v=128*(t-1)//59') == 1 and SH.count('v=128*(t-1)//59') == 1
if mode == 'plain':
    SC = SC.replace('v=128*(t-1)//59', 'v=(128*t-1)//59')
    SH = SH.replace('v=128*(t-1)//59', 'v=(128*t-1)//59')
SH = SH.replace('exec(open("thresholds/ninth_tenth/programs/smallcap.py").read())', 'exec(SC)')
SH = SH.split('print("m n P T')[0]
N = {'SC': SC}            # plain N (short.py)
exec(SH, N)
U = {'SC': SC, 'SHORT': SH + 'print("m n P T'}   # capfive variant (section U)
CF = open("thresholds/ninth_tenth/programs/capfive.py").read().split('for m in range(67,78)')[0]
CF = CF.replace('open("thresholds/ninth_tenth/programs/short.py").read()', 'SHORT')
exec(CF, U)
vv = [0, 18, 16, 24, 12, 20, 8, 16, 14, 12]
def b_plus_Q10(m):
    k = m-2
    return m-1+(42*k+vv[k % 10])//10-9
def rows(path):
    return [list(map(int, l.split())) for l in open(path).read().splitlines()[1:]]

print('mode', mode)
# 1. every row of the ORIGINAL short.out, same (m, n, P), corrected A
bad = []; worst = None; Achg = 0
for r in rows('thresholds/ninth_tenth/programs/short_prerepair.out'):
    m, n, P, T, h0, A, tot = r[:7]
    c = N['certificate'](m, n, P)
    ok = c is not None and N['dense'](m, n)
    if not ok: bad.append((m, n)); continue
    assert c[2] == T and c[3] == h0
    if mode == 'fixed': assert c[4] <= A and c[5] <= tot
    Achg += c[4] != A
    if worst is None or m-c[5] < worst[0]: worst = (m-c[5], m, n)
print('original short.out rows: %d, fail %d %s, A changed %d, smallest margin m-total %s'
      % (len(rows('thresholds/ninth_tenth/programs/short_prerepair.out')), len(bad), bad[:10], Achg, worst))
# 2. every row of the corrected short.out (file of the run being checked)
fx = rows('thresholds/ninth_tenth/programs/short.out')
bad = [r[0] for r in fx if not (N['dense'](r[0], r[1]) and N['certificate'](r[0], r[1], r[2]))]
print('corrected short.out rows: %d, fail %d %s, min m-total %d'
      % (len(fx), len(bad), bad[:10], min(r[0]-r[6] for r in fx)))
end = {r[0]: r[1] for r in fx}

# 3. section U (capfive) rows used for k = 69..75
print('section U rows: m n need total margin(m-total) pass(total<m)')
umin = None; ufail = []
for m in range(71, 78):
    for n, need in ((5*m-17, 'Q9'), (b_plus_Q10(m), 'Q10')):
        if m == 71 and need == 'Q10': continue        # k = 69 is not claimed for Q_10
        assert U['dense'](m, n)
        A, t, h = U['cap'](m, n)
        best = min((U['test'](m, n, P, A), P) for P in range(5000, 6400))
        tot = best[0][0]; ok = tot < m and U['certificate'](m, n, best[1]) is not None
        print(' U', m, n, need, tot, m-tot, ok, 'A', A, 'T', t, 'P', best[1])
        if not ok: ufail.append((m, n))
        if umin is None or m-tot < umin[0]: umin = (m-tot, m, n)
print('section U: fail %s, smallest margin %s' % (ufail, umin))

# 4. section N rows used for Q_9 (m >= 75, n >= 5m-17) and Q_10 (m >= 78, 5n >= 26k-28)
if mode == 'plain':
    print('section N endpoint slack: skipped (the endpoints in work/short.out are certified for the fixed bound only)')
else:
  print('section N rows: m endpoint need9 slack9 need10 slack10')
  f9 = []; f10 = []; s9 = None; s10 = None
  for m in range(75, 851):
      k = m-2; n = end[m]
      n9 = 5*m-17; n10 = -(-(26*k-28)//5) if m >= 78 else None
      if n < n9: f9.append(m)
      if s9 is None or n-n9 < s9[0]: s9 = (n-n9, m)
      if n10 is not None:
          if 5*n < 26*k-28: f10.append(m)
          if s10 is None or n-n10 < s10[0]: s10 = (n-n10, m)
      if m <= 90 or m % 50 == 0 or m in (449, 450, 740, 850):
          print(' N', m, n, n9, n-n9, n10, None if n10 is None else n-n10)
  print('section N: Q9 fail %s, smallest order slack %s; Q10 fail %s, smallest order slack %s'
        % (f9, s9, f10, s10))

# 5. total margin of the plain N certificate exactly at the needed order (best P of short.py's grid)
def grid(m):
    if m < 110: return [*range(4200, 9601, 200), 5380]
    if m < 250: return range(3600, 6100, 200)
    if m < 450: return range(3100, 4300, 100)
    return [3020, 3050, 3100, 3150, 3200, 3300, 3400]
mm = None; low = []
for m in range(75, 851):
    k = m-2
    for n in ([5*m-17] + ([-(-(26*k-28)//5)] if m >= 78 else [])):
        if not N['dense'](m, n): low.append((m, n, 'dense')); continue
        c = [N['certificate'](m, n, P) for P in grid(m)]
        c = [x for x in c if x]
        if not c: low.append((m, n, 'none')); continue
        g = max(m-x[5] for x in c)
        if mm is None or g < mm[0]: mm = (g, m, n)
print('plain N at the needed order (m>=75): no certificate at %s; smallest best margin m-total %s'
      % (low[:10], mm))
