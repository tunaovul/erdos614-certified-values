# Exact check of the small-set bound in section N (run from the root of the repository: python3 -I thresholds/ninth_tenth/programs/bound.py).
from fractions import Fraction as F
from math import comb

def repair(delta, p):
    # expected number of permanent vertices added for one vertex with delta listed
    # neighbours: 2 if none of them is permanent, 1 if exactly one is
    q = 1 - p
    return 2*q**delta + delta*p*q**(delta-1)

# brute force over all 2^8 patterns for delta=8, p=1/2
brute = F(sum(max(0, 2-bin(s).count('1')) for s in range(256)), 256)
assert brute == repair(8, F(1, 2)) == F(5, 128) == F(10, 256)
frac = F(1, 2) + repair(8, F(1, 2))
assert frac == F(69, 128) and 1 - frac == F(59, 128)
print('p=1/2, delta=8: additions', repair(8, F(1, 2)), 'final fraction', frac,
      'removals', 1-frac, float(1-frac))
print('old text 1/2+5/256 =', F(1, 2)+F(5, 256), float(F(1, 2)+F(5, 256)))
# Fable's alternative p = 43/100
f43 = F(43, 100) + repair(8, F(43, 100))
print('p=43/100: final fraction', float(f43), 'removals', float(1-f43), 'exceeds .48:', 1-f43 > F(48, 100))
assert 1 - f43 > F(48, 100)
# section C constant, for comparison
c14 = F(35, 100) + repair(14, F(35, 100))
print('section C, delta=14, p=.35: final fraction', float(c14), '< .38:', c14 < F(38, 100))
assert c14 < F(38, 100)

# v from T: old (largest v with .48 v < T), corrected (largest v with ceil(59 v/128) < T),
# and the literal corrected form without integer rounding (largest v with 59 v/128 < T)
def v_old(t): return (25*t-1)//12
def v_new(t): return 128*(t-1)//59
def v_plain(t): return (128*t-1)//59
for t in range(6, 101):
    # defining properties
    assert F(59*v_new(t), 128) <= t-1 < F(59*(v_new(t)+1), 128)
    assert F(59*v_plain(t), 128) < t <= F(59*(v_plain(t)+1), 128)
    assert F(48*v_old(t), 100) < t <= F(48*(v_old(t)+1), 100)
print('T  v_old v_new v_plain')
for t in range(6, 41):
    print(t, v_old(t), v_new(t), v_plain(t))
print('first T with v_new > v_old:', min(t for t in range(6, 101) if v_new(t) > v_old(t)))
print('v_new <= v_old for all 6 <= T <= 30:', all(v_new(t) <= v_old(t) for t in range(6, 31)))
