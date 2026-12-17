#!/usr/bin/env python3
"""xgen3b.py <scratch>: second-generator check (uniform_3b) of every list that run_m.py built with SKIPX=1 for
m = 14, 15, i.e. every '[gen] <kind><n> cap <c>: ... SKIPPED' line of logs/run_m14.log and logs/run_m15.log.
(a) First generator: re-run uniform2/gen.c exactly as run_m.dump() does (same cutoffs, same dump file) and read its
    classes per edge number; also recount the dumped file (the input blob3 reads): lines per edge number and
    distinct lines.
(b) Second generator: check2/gen.c, mode 1, run once per (kind, n) at the largest cap c* used, with the cutoffs
    dump() passes for c*; its log is logs/x3b_gen2_<kind><n>_cap<c*>.log (launched separately; see uniform_3.md 3b).
    kind 'all': the orbit sums of that run must be C(C(n,2),e) for every e <= c* (completeness of the second list
    for each e, whatever the cutoffs), so its class counts are the true counts, and the first-generator list for
    every cap c <= c* must agree with them for every e <= c.  kind 'f4': one cap per n; counts must agree.
Needs gen (uniform2/gen.c) in <scratch>.  Prints one line per list, then ALL MATCH or the exact discrepancy."""
import sys, os, re, math, subprocess
import dich
D = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(HERE, 'logs')
C2 = lambda n: n*(n-1)//2
lists = set()
for m in (14, 15):
    for l in open(os.path.join(L, f'run_m{m}.log')):
        r = re.match(r'\s*\[gen\] (all|f4)(\d+) cap (\d+): (\d+) graphs; second generator: SKIPPED', l)
        if r: lists.add((r.group(1), int(r.group(2)), int(r.group(3)), int(r.group(4))))
def cutoffs(kind, n, cap):
    if kind == 'all': return [min(C2(j), cap) for j in range(1, n+1)], n+2
    return [min(dich.ex(j, 4), cap) for j in range(1, n+1)], 4
def first(kind, n, cap):
    U, M = cutoffs(kind, n, cap); f = f'x3b_{kind}{n}_cap{cap}.txt'
    out = subprocess.run(f'DUMP={f} DUMPFROM={n} STOPAT={n} ./gen {n+1} {M} 0 ' + ' '.join(map(str, U)), shell=True,
                         cwd=D, capture_output=True, text=True, check=True).stdout
    line = [l for l in out.splitlines() if f'level {n-1} -> {n} ' in l][0]
    hist = {int(x.split(':')[0]): int(x.split(':')[1]) for x in line.split('by edges:')[1].split(';')[0].split()}
    fh, lines = {}, set()
    for l in open(os.path.join(D, f)):
        p = l.split(); assert int(p[0]) == n
        e = sum(bin(int(w, 16)).count('1') for w in p[1:]); fh[e] = fh.get(e, 0) + 1; lines.add(hash(l))
    nl = sum(fh.values()); os.remove(os.path.join(D, f))
    return hist, fh, nl, len(lines)
def second(kind, n, cap):
    fn = os.path.join(L, f'x3b_gen2_{kind}{n}_cap{cap}.log')
    txt = open(fn).read()
    U, M = cutoffs(kind, n, cap)
    run = re.search(r'RUN n=(\d+) m=(\d+) E=0 mode=1 U=([\d ]*)split=(\S+)', txt)
    assert run and int(run.group(1)) == n and int(run.group(2)) == M and list(map(int, run.group(3).split())) == U[:-1], fn
    split = run.group(4)
    h, lab = {}, {}
    for l in txt.splitlines():
        if l.startswith('E '):
            p = l.split(); h[int(p[1])] = int(p[3]); lab[int(p[1])] = int(p[5])
    return h, lab, split, fn
bad = 0
for kind, n in sorted({(k, n) for k, n, c, g in lists}):
    caps = sorted(c for k, nn, c, g in lists if (k, nn) == (kind, n)); cs = caps[-1]
    if 'TOTAL classes' not in open(os.path.join(L, f'x3b_gen2_{kind}{n}_cap{cs}.log')).read():
        print(f'{kind}{n}: second-generator log for cap {cs} not finished: PENDING'); bad += 1; continue
    h2, lab, split, fn = second(kind, n, cs)
    if kind == 'all':
        orb = all(lab.get(e) == math.comb(C2(n), e) for e in range(cs+1))
        print(f'{kind}{n}: second generator cap {cs} ({os.path.basename(fn)}, split {split}): orbit sums = C({C2(n)},e) for all e <= {cs}: {orb}', flush=True)
        if not orb: bad += 1; print('  orbit sums:', {e: (lab.get(e), math.comb(C2(n), e)) for e in range(cs+1)})
    else:
        print(f'{kind}{n}: second generator cap {cs} ({os.path.basename(fn)}, split {split})', flush=True)
    for c in caps:
        g = [gg for k, nn, cc, gg in lists if (k, nn, cc) == (kind, n, c)][0]
        hist, fh, nl, nd = first(kind, n, c)
        want = {e: v for e, v in h2.items() if e <= c}
        ok = hist == want and fh == hist and nl == nd == g == sum(hist.values())
        print(f'  cap {c}: first generator {sum(hist.values())} graphs (run_m log: {g}; dump lines {nl}, distinct {nd}); '
              f'classes per e <= {c} vs second generator: {"MATCH" if ok else "MISMATCH"}', flush=True)
        if not ok:
            bad += 1
            for e in sorted(set(hist) | set(want) | set(fh)):
                if hist.get(e) != want.get(e) or fh.get(e) != hist.get(e): print(f'    e={e}: first {hist.get(e)} dump {fh.get(e)} second {want.get(e)}')
print('ALL MATCH' if not bad else f'{bad} DISCREPANCIES')
