"""Which small cells of the seventh threshold need the unrefereed stage-5/6 certificates of q56?
Same run as s7.py, but the bound P may use only refereed inputs: stage 5 for k >= 21 and stage 6 for k >= 28
(REPORT3).  Usage: python3 -B thresholds/q7/ep2/s7_inputs.py k_lo k_hi   (output of "24 36": s7_inputs_24_36.out)"""
import sys
import s7
from s7 import S, H7

def setup(m, cert7m, cert7p):
    s7.setup(m, cert7m, cert7p)
    S.OK5M.clear(); S.OK5M.update(range(23, m))      # orders r = k + 2 with k >= 21
    S.OK6M.clear(); S.OK6M.update(range(30, m))      # orders r = k + 2 with k >= 28

if __name__ == '__main__':
    cm, cp = [], []
    for k in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        m = k + 2
        setup(m, cm, cp); a = S.decide(m, H7(k) - 1, 7)
        if a: cm.append(m)
        setup(m, cm, cp); b = a and S.decide(m, H7(k), 8)
        if b: cp.append(m)
        print('refereed inputs only  k=%d : saving<=6 at N=H_7-1: %s ; saving<=7 at N=H_7: %s' % (k, a, b if a else 'not tried'), flush=True)
    print('certified pre-jump k:', [x - 2 for x in cm]); print('certified jump k:', [x - 2 for x in cp])
