#!/usr/bin/env python3
# Independent adversarial test of uniform_2 Lemma 10 (profile/demand), uniform_3 R1/R2/R3 and blob3's tables.
# Written from the definitions in uniform_2.md sec. 2 / uniform_3.md sec. 2 only.
import sys, random, itertools, subprocess, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'uniform3'))
import dich
from math import comb
def deg(A, v, W): return (A[v] & W).bit_count()
def good(A, W):  # induced min degree >= 2
    t = W
    while t:
        v = (t & -t).bit_length() - 1; t &= t - 1
        if (A[v] & W).bit_count() < 2: return False
    return True
def has_good(A, verts, r):
    for c in itertools.combinations(verts, r):
        W = 0
        for v in c: W |= 1 << v
        if good(A, W): return True
    return False
def bits(c):
    W = 0
    for v in c: W |= 1 << v
    return W
def profile(A, S, m):
    P = 0
    for r in range(2, min(m - 2, len(S)) + 1):
        sets = [bits(c) for c in itertools.combinations(S, r)]
        if any(good(A, W) for W in sets): P |= 1 << (3*(r-2))
        ok1 = True
        for s in S:
            if not any((W >> s & 1) and (A[s] & W).bit_count() >= 1 and all((A[w] & W).bit_count() >= 2 for w in S if (W >> w & 1) and w != s) for W in sets):
                ok1 = False; break
        if ok1: P |= 1 << (3*(r-2)+1)
        ok2 = True
        for s1, s2 in itertools.combinations_with_replacement(S, 2):
            if not any((W >> s1 & 1) and (W >> s2 & 1) and all((A[w] & W).bit_count() + (w == s1) + (w == s2) >= 2 for w in S if W >> w & 1) for W in sets):
                ok2 = False; break
        if ok2: P |= 1 << (3*(r-2)+2)
    return P
def demand(A, U, T, m):
    D = 0
    for j in range(2, m - 1):
        if j > len(U): break
        for c in itertools.combinations(U, j):
            X = bits(c); ds = [(A[x] & X).bit_count() for x in c]
            if 0 in ds: continue
            E1 = [x for x, d in zip(c, ds) if d == 1]
            if len(E1) <= 2 and all(T >> x & 1 for x in E1): D |= 1 << (3*(m - j - 2) + len(E1))
    return D
def fm_free_with(A, n, m, a, b):  # would adding edge ab create a good m-set? (A already has ab)
    others = [v for v in range(n) if v != a and v != b]
    for c in itertools.combinations(others, m - 2):
        if good(A, bits(c) | (1 << a) | (1 << b)): return False
    return True
def sample(n, m, rng, pS):
    S = list(range(m - 1)); U = list(range(m - 1, n))
    A = [0]*n
    def add(a, b): A[a] |= 1 << b; A[b] |= 1 << a
    def rem(a, b): A[a] &= ~(1 << b); A[b] &= ~(1 << a)
    E = [(a, b) for a in range(n) for b in range(a+1, n)]
    rng.shuffle(E)
    # bias: try S-edges with prob pS first
    mode = rng.choice(['S', 'U', 'R'])
    if mode == 'S': E.sort(key=lambda e: (0 if (e[0] in S and e[1] in S and rng.random() < pS) else 1))
    elif mode == 'U': E.sort(key=lambda e: (0 if (e[0] in U and e[1] in U and rng.random() < pS) else 1))
    for a, b in E:
        if b in U and a in S and (A[b] & ((1 << (m-1)) - 1)): continue  # <= 1 neighbour in S
        add(a, b)
        if not fm_free_with(A, n, m, a, b): rem(a, b)
    return A, S, U
def e_of(A, W): return sum((A[v] & W).bit_count() for v in range(len(A)) if W >> v & 1) // 2
def enc(A, verts):  # blob3 dump line for the induced graph on verts (relabelled 0..)
    k = len(verts); w = 0
    for j in range(1, k):
        for i in range(j):
            if A[verts[i]] >> verts[j] & 1: w |= 1 << (j*(j-1)//2 + i)
    return f'{k} {w & ((1<<64)-1):x} {w >> 64:x} 0\n'
def blob(mode, m, verts, A, flag=0):
    k = len(verts); open('one.txt', 'w').write(enc(A, verts))
    args = ['./blob3', mode, str(m), str(k), '0'] + ([str(flag)] if mode == 'U' else []) + [f'0-{k*(k-1)//2}', 'one.t']
    subprocess.run(args, stdin=open('one.txt'), capture_output=True, check=True)
    return {int(l.split()[0], 16): int(l.split()[1]) for l in open('one.t')}
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
best = {}
stats = dict(samples=0, l10_viol=0, r1_viol=0, r2_viol=0, r3_viol=0, blobS_mis=0, blobU_mis=0, withS=0)
for m in tuple(int(x) for x in sys.argv[3].split(",")):
    for n in range(m + 1, 2*m - 2):
        for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 6):
            A, S, U = sample(n, m, rng, rng.choice([0.3, 0.6, 0.9, 1.0]))
            Smask = bits(S)
            if not good(A, Smask): continue
            stats['withS'] += 1
            T = sum(1 << u for u in U if A[u] & Smask)
            eS, eU = e_of(A, Smask), e_of(A, bits(U))
            P = profile(A, S, m); D = demand(A, U, T, m)
            if P & D: stats['l10_viol'] += 1; print('L10 VIOLATION', m, n, A)
            nS, nU = m - 1, len(U)
            for r in range(3, m - 2):
                if eS > dich.ex(nS, r) and eU > dich.ex(nU, m - r): stats['r1_viol'] += 1; print('R1 VIOLATION', m, n, r, eS, eU)
                if eS > dich.ex(nS, r) and not (P >> (3*(r-2)) & 1): stats['r3_viol'] += 1; print('R3/ex* VIOLATION', m, n, r, eS)
            if m >= 7 and eU > dich.ex(nU, m - 4) and has_good(A, S, 4): stats['r2_viol'] += 1; print('R2 VIOLATION S', m, n)
            if m >= 7 and eS > dich.ex(nS, m - 4) and len(U) >= 4 and has_good(A, U, 4): stats['r2_viol'] += 1; print('R2 VIOLATION U', m, n)
            # blob3 vs definitions
            bs = blob('S', m, S, A)
            if bs != {P: eS}: stats['blobS_mis'] += 1; print('blobS mismatch', m, n, bs, P, eS)
            myU = {}
            for Tm in range(1 << nU):
                TT = sum(1 << U[i] for i in range(nU) if Tm >> i & 1)
                d = demand(A, U, TT, m); v = eU + bin(Tm).count('1')
                if v > myU.get(d, -1): myU[d] = v
            bu = blob('U', m, U, A, 0)
            if bu != myU: stats['blobU_mis'] += 1; print('blobU mismatch', m, n)
            stats['samples'] += 1
            tot = eS + eU + bin(T).count('1'); key = (m, n)
            best[key] = max(best.get(key, (0,)), (tot, eS, eU, bin(T).count('1')))
print(stats)
for k in sorted(best): print(k, 'best total (e,eS,eU,|T|)', best[k], 'ex*', dich.ex(k[1], k[0]) if k[1] > k[0] else '-')
