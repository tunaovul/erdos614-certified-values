"""Controls: the engine with the additions of s7.py must not exclude cells where graphs exist:
saving 7 at N = H_7 (construction, k >= 15) and saving 6 at N = H_7 - 1 (stage 6 padded)."""
import sys
import s7
from s7 import S, H7, setup
bad = 0
for k in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    m = k + 2
    setup(m, [], []); a = S.decide(m, H7(k), 7)
    setup(m, [], []); b = S.decide(m, H7(k) - 1, 6)
    bad += a or b
    print('control k=%d: excludes existing saving 7 at H_7: %s ; excludes existing saving 6 at H_7-1: %s' % (k, a, b), flush=True)
print('control failures:', bad)
