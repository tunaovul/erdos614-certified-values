#!/usr/bin/env python3
"""run_m.py m scratch [bflag]: two-blob certificates for BAND(m,t), 1 <= t <= m-4, and BDRY(m)   (m = k+2).
For each case: edge ranges of S and U from dich.py (spectrum dichotomy), restricted generators, blob3 tables,
blob3 C.  Sources of graphs (each list is complete for its class; see uniform_3.md section 2):
  n <= 10            : the full list of graphs on n vertices (uniform2/gen.c, counts 274668 / 12005168 at n = 9, 10)
  dense interval     : complements of ALL graphs on n vertices with <= C(n,2)-lo edges
  sparse interval    : ALL F_4-free graphs with <= hi edges, if dich proves that the partner forces F_4-freeness
                       (every surviving partner has > ex*(n_partner, m-4) edges); otherwise ALL graphs with <= hi edges
Needs in scratch: gen (uniform2/gen.c), gen2 (check2/gen.c), blob3, all9.txt (levels 2..9), all10.txt (level 10):
  DUMP=all9.txt  DUMPFROM=2  STOPAT=9  ./gen 11 12 0 0 1 3 6 10 15 21 28 36 45
  DUMP=all10.txt DUMPFROM=10 STOPAT=10 ./gen 11 12 0 0 1 3 6 10 15 21 28 36 45
Guard (review3 fix): a graph list that is missing, empty, or shorter than it should be is an ERROR (exit 1), never
"PROVED".  Every blob3 call must read exactly the expected number of graphs (A000088(n) for the full lists on
n <= 10 vertices, the generator's own count for dumped lists) and use at least one; empty tables abort the run."""
import sys, os, subprocess, math
import dich
m = int(sys.argv[1]); D = sys.argv[2]; BFLAG = sys.argv[3] if len(sys.argv) > 3 else '2'
C2 = lambda n: n*(n-1)//2
A000088 = {1: 1, 2: 2, 3: 4, 4: 11, 5: 34, 6: 156, 7: 1044, 8: 12346, 9: 274668, 10: 12005168}  # graphs on n vertices
def die(msg): raise SystemExit(f'ERROR: {msg}')
def sh(cmd):
    r = subprocess.run(cmd, shell=True, cwd=D, capture_output=True, text=True)
    if r.returncode: die(f'command failed: {cmd}\n{r.stdout}{r.stderr}')
    return r.stdout
for tool in ('gen', 'blob3'):
    if not os.access(os.path.join(D, tool), os.X_OK): die(f'{tool} not built in {D}')
def intervals(s):
    out = []; i = 0
    while i < len(s):
        j = i
        while j+1 < len(s) and s[j+1] == s[j]+1: j += 1
        out.append((s[i], s[j])); i = j+1
    return out
made = {}
NOPRUNE = os.environ.get('NOPRUNE') == '1'
PROVED = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'proved.txt')
def record(name):
    """append the proved upper bound ex*(n,m) <= value to proved.txt (used by dich.ex for later m)"""
    if name.startswith('BAND'): t = int(name.split(',')[1][:-1]); n, v = m+t, C2(m-1)+t+1
    else: n, v = 2*m-3, C2(m-1)+m-1
    have = open(PROVED).read().split('\n') if os.path.exists(PROVED) else []
    if f'{n} {m} {v}' not in have: open(PROVED, 'a').write(f'{n} {m} {v}\n')
def dump(n, kind, cap):
    """kind 'all': all graphs on n vertices with <= cap edges; 'f4': all F_4-free ones.
    Returns (file name, number of graphs in the file)."""
    key = (n, kind)
    if key in made and made[key][0] >= cap: return f'{kind}{n}.txt', made[key][1]
    if kind == 'all': U = [min(C2(j), cap) for j in range(1, n+1)]; M = n+2
    else: U = [min(dich.ex(j, 4), cap) for j in range(1, n+1)]; M = 4
    out = sh(f'DUMP={kind}{n}.txt DUMPFROM={n} STOPAT={n} ./gen {n+1} {M} 0 ' + ' '.join(map(str, U)))
    lines = [l for l in out.splitlines() if f'level {n-1} -> {n} ' in l]
    if not lines: die(f'generator printed no level {n} line for {kind}{n} cap {cap}')
    hist = {int(x.split(':')[0]): int(x.split(':')[1]) for x in lines[0].split('by edges:')[1].split(';')[0].split()}
    count = sum(hist.values())
    if count == 0: die(f'generator produced an empty list {kind}{n} cap {cap}')
    # independent count: check2/gen.c (canonical augmentation DFS), classes per edge number; for kind 'all' also
    # sum of orbit sizes = C(C(n,2), e) (orbit-stabiliser), which proves completeness of that solver's list.
    if os.environ.get('SKIPX') == '1':   # second generator skipped (slow for n >= 13); the list is then NOT double-checked
        print(f'  [gen] {kind}{n} cap {cap}: {count} graphs; second generator: SKIPPED', flush=True); made[key] = (cap, count); return f'{kind}{n}.txt', count
    if not os.access(os.path.join(D, 'gen2'), os.X_OK): die(f'gen2 not built in {D} (or set SKIPX=1)')
    out2 = sh(f'./gen2 {n} {M} 0 ' + ' '.join(map(str, U[:-1])) + ' 1')
    h2 = {}; ok_lab = True
    for l in out2.splitlines():
        if l.startswith('E '):
            p = l.split(); e = int(p[1])
            if e <= cap:
                h2[e] = int(p[3])
                if kind == 'all' and int(p[5]) != math.comb(C2(n), e): ok_lab = False
    status = 'MATCH' if h2 == hist else 'MISMATCH'
    print(f'  [gen] {kind}{n} cap {cap}: {count} graphs; second generator classes per edge number: {status}'
          + (f'; orbit sums = C({C2(n)},e) for all e <= {cap}: {ok_lab}' if kind == 'all' else ''), flush=True)
    if status != 'MATCH' or not ok_lab: die('generator cross-check failed')
    made[key] = (cap, count); return f'{kind}{n}.txt', count
def side(mode, n, rng, partner_n, partner_min_for, flag, tag):
    """build tables for one side; returns list of table files"""
    files = []
    for (lo, hi) in intervals(rng):
        r = f'{lo}-{hi}'; out = f'{tag}_{mode}{n}_{lo}_{hi}.t'
        if n <= 10: src, comp = ('all10.txt' if n == 10 else 'all9.txt'), 0; why = 'full list'; expect = A000088[n]
        elif 2*lo > C2(n): (src, expect), comp = dump(n, 'all', C2(n)-lo), 1; why = f'complements of all graphs with <= {C2(n)-lo} edges'
        else:
            pm = partner_min_for(lo, hi)
            if pm > dich.ex(partner_n, m-4): (src, expect), comp = dump(n, 'f4', hi), 0; why = f'F_4-free (partner has >= {pm} > ex*({partner_n},{m-4}) = {dich.ex(partner_n, m-4)} edges)'
            else: (src, expect), comp = dump(n, 'all', hi), 0; why = f'all graphs with <= {hi} edges'
        if not os.path.isfile(os.path.join(D, src)): die(f'graph list {src} missing in {D}')
        fl = f'{flag} ' if mode == 'U' else ''
        o = sh(f'./blob3 {mode} {m} {n} {comp} {fl}{r} {out} < {src}').strip()
        # guard: the list must be complete (exact count of n-vertex lines) and the table non-empty
        try:
            nread = int(o.split('lines read ')[1].split(',')[0]); nused = int(o.split('graphs used ')[1].split(',')[0])
            nkeys = int(o.split('distinct keys ')[1].split()[0])
        except (IndexError, ValueError): die(f'cannot parse blob3 output: {o!r}')
        if nread != expect: die(f'{src}: read {nread} graphs on {n} vertices, expected {expect} (incomplete or wrong list)')
        if nused == 0 or nkeys == 0: die(f'{src}: no graph on {n} vertices in [{lo},{hi}] passed the filters; empty table ({mode})')
        print(f'  {mode}: e in [{lo},{hi}] from {why}: {o.split(": ",1)[1]}', flush=True); files.append(out)
    return files
def case(name, nU, target, flag, minU):
    nS = m-1
    F = []
    for a in range(nS, C2(nS)+1):
        for b in range(minU, C2(nU)+1):
            if a+b+nU < target: continue
            if any(a > dich.ex(nS, r) and b > dich.ex(nU, m-r) for r in range(3, m-2)): continue
            F.append((a, b))
    A = sorted({a for a, b in F}); B = sorted({b for a, b in F})
    print(f'{name}: |S|={nS} |U|={nU} target {target} flag {flag}; surviving e(S) in {dich.fmt(A)}, e(U) in {dich.fmt(B)}', flush=True)
    if not F: print(f'RESULT {name}: no surviving edge pair => PROVED by the dichotomy alone', flush=True); record(name); return
    tag = name.replace('(', '_').replace(')', '').replace(',', '_')
    uf = side('U', nU, B, nS, lambda lo, hi: min(a for a, b in F if lo <= b <= hi), flag, tag)
    # V-pruning: every S with e(S) >= lo has profile bits (r,0) for all r with lo > ex*(nS,r)  (mask P0); a compatible
    # (U,T) has demand & P0 = 0, so val <= Vmax := max of the U tables over such demands, and e(S) >= target - Vmax.
    rows = [(int(l.split()[0], 16), int(l.split()[1])) for f in uf for l in open(os.path.join(D, f))]
    if not rows: die(f'{name}: the U tables are empty; refusing to prune or to report PROVED')
    A2 = []
    for (lo, hi) in intervals(A):
        P0 = sum(1 << (3*(r-2)) for r in range(3, m-2) if lo > dich.ex(nS, r))
        vmax = max([v for k, v in rows if k & P0 == 0], default=-10**6)
        lo2 = max(lo, target - vmax)
        if NOPRUNE: lo2 = lo
        if lo2 != lo: print(f'  V-pruning: S interval [{lo},{hi}] -> [{lo2},{hi}] (P0={P0:x}, Vmax={vmax})' if lo2 <= hi else f'  V-pruning: S interval [{lo},{hi}] is empty (P0={P0:x}, Vmax={vmax})', flush=True)
        A2 += [a for a in A if lo2 <= a <= hi]
    A = A2
    sf = side('S', nS, A, nU, lambda lo, hi: min(b for a, b in F if lo <= a <= hi), 0, tag) if A else []
    if not sf: print(f'RESULT {name}: no S survives V-pruning => PROVED', flush=True); record(name); return
    o = sh(f'./blob3 C {target} ' + ' '.join(sf) + ' -- ' + ' '.join(uf))
    for l in o.splitlines():
        if l.startswith(('ARGMAX', 'REACH')): print('  ' + l)
    res = [l for l in o.splitlines() if l.startswith('RESULT')]
    if not res: die(f'{name}: blob3 C printed no RESULT line')
    res = res[0]
    if ' profiles=0 ' in res or ' demands=0 ' in res: die(f'{name}: empty profile or demand table in the pairing step: {res}')
    best = int(res.split('= ')[1].split(' ;')[0])
    print(f'RESULT {name}: {res[7:]} => ' + ('PROVED' if best < target else 'NOT PROVED'), flush=True)
    if best < target: record(name)
    else: raise SystemExit(f'NOT PROVED: {name} (stop)')
base = C2(m-1)
for t in range(1, m-3):
    case(f'BAND({m},{t})', t+1, base+t+2, 1, (t+2)//2)
case(f'BDRY({m})', m-2, base+m, int(BFLAG), m-2)
