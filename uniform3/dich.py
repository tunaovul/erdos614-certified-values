#!/usr/bin/env python3
"""dich.py -- spectrum dichotomy: edge ranges of S and U that a two-blob counterexample can have.
Setting (uniform_2.md, Lemma 10, a = 0 row): V = S u U, H F_m-free, e(S)+e(U)+|T| >= target, |T| <= |U|.
If e(S) > ex*(|S|,r) and e(U) > ex*(|U|,m-r) (3 <= r <= m-3) then S has an r-set W and U an (m-r)-set X, both of
min degree >= 2, and W u X is an m-set of min degree >= 2: impossible.  ex*(n,r) is read from the exhaustive logs
of BOTH solvers (exact/logs, check2/logs; they must agree); ex*(n,3) = floor(n^2/4) (Mantel); ex*(n,r) = C(n,2)
for n < r; ex*(r,r) = C(r-1,2)+1 (a graph on r vertices is F_r-free iff it has a vertex of degree <= 1).
Output: for each case the sets A = {e(S)} and B = {e(U)} that survive; the generators only list those.
usage: dich.py m nS nU target [minS]   (minS = nS when delta(S) >= 2 is known)"""
import re, os, sys
here = os.path.dirname(os.path.abspath(__file__))
def load(d, pat):
    t = {}
    for f in os.listdir(d):
        mm = re.fullmatch(r'm(\d+)_n(\d+)\.log', f)
        if not mm: continue
        r = re.search(pat, open(os.path.join(d, f)).read())
        if r: t[(int(mm.group(2)), int(mm.group(1)))] = int(r.group(1))
    return t
t1 = load(os.path.join(here, '../exact/logs'), r'RESULT.*FOUND max_edges=(\d+)')
t2 = load(os.path.join(here, '../check2/logs'), r'RESULT max_edges=(\d+)')
# upper bounds proved by run_m.py in this chain (BAND/BDRY for m >= 11): lines "n m value" in proved.txt
extra = {}
if os.path.exists(os.path.join(here, 'proved.txt')):
    for l in open(os.path.join(here, 'proved.txt')):
        if l.strip(): n_, r_, v_ = map(int, l.split()); extra[(n_, r_)] = v_
def ex(n, r):
    c = n*(n-1)//2
    if n < r: return c
    if r == 3: return n*n//4
    if n == r: return (r-1)*(r-2)//2 + 1
    if (n, r) in extra: return extra[(n, r)]
    a, b = t1.get((n, r)), t2.get((n, r))
    if a is None or b is None or a != b: raise SystemExit(f'ex*({n},{r}) not certified twice: {a} {b}')
    return a
def ranges(m, nS, nU, target, minS=0, minU=0):
    F = []
    for a in range(minS, nS*(nS-1)//2 + 1):
        for b in range(minU, nU*(nU-1)//2 + 1):
            if a + b + nU < target: continue
            if any(a > ex(nS, r) and b > ex(nU, m-r) for r in range(3, m-2)): continue
            F.append((a, b))
    return sorted({a for a, b in F}), sorted({b for a, b in F})
def fmt(s):
    out = []; i = 0
    while i < len(s):
        j = i
        while j+1 < len(s) and s[j+1] == s[j]+1: j += 1
        out.append(f'{s[i]}-{s[j]}'); i = j+1
    return ','.join(out) if out else 'none'
if __name__ == '__main__':
    m, nS, nU, target = map(int, sys.argv[1:5]); minS = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    minU = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    A, B = ranges(m, nS, nU, target, minS, minU)
    used = sorted({(n, r) for n, nn in ((nS, nS), (nU, nU)) for r in range(3, m-2) if 3 < r < n})
    print(fmt(A), fmt(B))
    print('# ex* used:', ' '.join(f'({n},{r})={ex(n,r)}' for n, r in used), file=sys.stderr)
