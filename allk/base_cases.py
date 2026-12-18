#!/usr/bin/env python3
"""Base cases of the induction in PROOF_ALL_K.md, read from the logs of both exact solvers.

The induction needs, for every 4 <= m <= 9 (k = m - 2 <= 7),
    BAND(m):  ex*(m+t, m) <= C(m-1,2) + t + 1   for 0 <= t <= m-4,
    BDRY(m):  ex*(2m-3, m) <= C(m,2).
This script reads ex*(n,m) for m <= n <= 2m-3 from exact/logs/m<m>_n<n>.log (solver 1) and
check2/logs/m<m>_n<n>.log (solver 2), and checks that both solvers give exactly these values.
With --consistency it also compares the available solver values for m = 10, 11 (n <= 2m-3) with the
formulas; those are not inputs of the proof, only a check of its first induction steps.
Usage: python3 allk/base_cases.py [--consistency]   (from the repository root or from allk/)"""
import os, re, sys
from math import comb

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def solver1(m, n):
    fn = os.path.join(root, "exact", "logs", f"m{m}_n{n}.log")
    if not os.path.exists(fn): return None
    s = open(fn).read()
    a = re.search(r"RESULT.*FOUND max_edges=(\d+)", s)
    b = re.search(r"RESULT n=\d+ m=\d+ E=(\d+) : NONE", s)
    return int(a.group(1)) if a else (int(b.group(1)) - 1 if b else None)

def solver2(m, n):
    fn = os.path.join(root, "check2", "logs", f"m{m}_n{n}.log")
    if not os.path.exists(fn): return None
    a = re.search(r"^RESULT max_edges=(\d+)", open(fn).read(), re.M)
    return int(a.group(1)) if a else None

def claimed(m, n):
    return comb(m - 1, 2) + (n - m) + 1 if n <= 2 * m - 4 else comb(m, 2)

def check(ms, required):
    bad = 0
    for m in ms:
        row = []
        for n in range(m, 2 * m - 2):
            a, b, c = solver1(m, n), solver2(m, n), claimed(m, n)
            if a is None and b is None and not required: continue
            ok = (a == c and b == c)
            bad += not ok
            row.append(f"n={n}:{a}/{b}" + ("" if ok else f" (claimed {c}) <-- MISMATCH"))
        print(f"m={m} (k={m-2}): " + "  ".join(row))
    return bad

print("base cases 4 <= m <= 9: ex*(n,m) for m <= n <= 2m-3, as 'solver 1 / solver 2'")
bad = check(range(4, 10), True)
print("BASE CASES: " + ("all equal the formulas in both solvers" if bad == 0 else f"{bad} MISMATCHES"))
if "--consistency" in sys.argv:
    print("consistency (not an input): available solver values for m = 10, 11")
    bad2 = check(range(10, 12), False)
    print("CONSISTENCY: " + ("agrees" if bad2 == 0 else f"{bad2} MISMATCHES"))
sys.exit(1 if bad else 0)
