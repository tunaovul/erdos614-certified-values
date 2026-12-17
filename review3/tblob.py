# random S (delta>=2, sparse to dense) and random U graphs at the pipeline's real m: blob3 tables vs definitions
import sys, random
sys.argv = sys.argv[:1]
from t10lib import *
rng = random.Random(5)
mis = 0; tests = 0
for (m, nS, cnt) in [(11, 10, 25), (12, 11, 12), (15, 11, 6), (13, 12, 3)]:
    for it in range(cnt):
        p = rng.choice([0.25, 0.35, 0.5, 0.8, 0.95])
        while True:
            A = [0]*nS
            for a in range(nS):
                for b in range(a+1, nS):
                    if rng.random() < p: A[a] |= 1 << b; A[b] |= 1 << a
            if min(x.bit_count() for x in A) >= 2: break
        S = list(range(nS)); P = profile(A, S, m); e = e_of(A, (1 << nS) - 1)
        bs = blob('S', m, S, A); tests += 1
        if bs != {P: e}: mis += 1; print('S MISMATCH', m, nS, p, bs, hex(P), e)
for (m, nU, cnt) in [(11, 8, 10), (12, 8, 10), (15, 8, 8), (15, 9, 3)]:
    for it in range(cnt):
        p = rng.choice([0.2, 0.3, 0.5, 0.8])
        A = [0]*nU
        for a in range(nU):
            for b in range(a+1, nU):
                if rng.random() < p: A[a] |= 1 << b; A[b] |= 1 << a
        U = list(range(nU)); eU = e_of(A, (1 << nU) - 1)
        for flag in (0, 1, 2):
            md = min(x.bit_count() for x in A)
            if flag == 1 and md < 1: continue
            if flag == 2 and md < 2: continue
            myU = {}
            for Tm in range(1 << nU):
                if flag == 1 and any(A[u].bit_count() + (Tm >> u & 1) < 2 for u in U): continue
                d = demand(A, U, Tm, m); v = eU + bin(Tm).count('1')
                if v > myU.get(d, -1): myU[d] = v
            bu = blob('U', m, U, A, flag); tests += 1
            if bu != myU: mis += 1; print('U MISMATCH', m, nU, flag)
print('tests', tests, 'mismatches', mis)
