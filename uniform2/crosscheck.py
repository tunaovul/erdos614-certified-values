#!/usr/bin/env python3
"""crosscheck.py dump m ns nu flag sfile ufile : recompute the blob.c tables in pure Python (definitions from
soundcheck.py) on all graphs of the dump and compare entry by entry with the binary tables written by blob.c."""
import sys, importlib.util, os, itertools
sys.argv_saved = sys.argv; fn, m, ns, nu, flag, sf, uf = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "soundcheck.py")).read().split("nH = nS = 0")[0]
src = src.replace("fn, m, nmin, nmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])", "").replace("stride = int(sys.argv[5]) if len(sys.argv) > 5 else 1", "")
exec(src)
bit = lambda P: sum(1 << ((r-2)*3+a) for r, a in P)
bs, bu = {}, {}
for line in open(fn):
    p = line.split(); n = int(p[0]); 
    if n not in (ns, nu): continue
    A = decode([int(x, 16) for x in p[1:]], n); e = sum(pc(a) for a in A)//2; mind = min(pc(a) for a in A)
    if n == ns and mind >= 2:
        k = bit(profile(A, m)); bs[k] = max(bs.get(k, -1), e)
    if n == nu:
        if flag and mind < 1: continue
        if flag == 2 and mind < 2: continue
        for T in range(1 << n):
            if flag and any(pc(A[v]) + (T >> v & 1) < 2 for v in range(n)): continue
            k = bit(demand(A, T, m)); bu[k] = max(bu.get(k, -1), e + pc(T))
def cmp(d, f, name):
    raw = open(f, "rb").read(); c = {i: (b if b < 128 else b-256) for i, b in enumerate(raw) if b != 255}
    print(name, "python entries", len(d), "C entries", len(c), "IDENTICAL" if d == c else "MISMATCH")
cmp(bs, sf, "S-table"); cmp(bu, uf, "U-table")
