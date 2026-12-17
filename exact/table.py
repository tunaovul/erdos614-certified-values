#!/usr/bin/env python3
"""Build the table of values from logs/ (RESULT lines) and check each has a certificate file."""
import re, glob, os
here = os.path.dirname(os.path.abspath(__file__))
val = {}
for fn in glob.glob(os.path.join(here, "logs", "m*_n*.log")):
    r = re.match(r"m(\d+)_n(\d+)\.log", os.path.basename(fn)); m, n = int(r.group(1)), int(r.group(2))
    s = open(fn).read()
    a = re.search(r"RESULT.*FOUND max_edges=(\d+)", s)
    b = re.search(r"RESULT n=\d+ m=\d+ E=(\d+) : NONE", s)
    if a: ex = int(a.group(1))
    elif b: ex = int(b.group(1)) - 1
    else: continue
    assert os.path.exists(os.path.join(here, "certs", f"H_n{n}_m{m}_e{ex}.txt")), (n, m, ex)
    t = re.search(r"total time ([\d.]+)s", s)
    val[(m, n)] = (ex, n*(n-1)//2 - ex, float(t.group(1)))
ms = sorted({m for m, n in val})
for m in ms:
    ns = sorted(n for mm, n in val if mm == m)
    print(f"k={m-2} (m={m}), n={ns[0]}..{ns[-1]}:")
    print("  ex* : " + " ".join(str(val[(m, n)][0]) for n in ns))
    print("  f   : " + " ".join(str(val[(m, n)][1]) for n in ns))
    print("  last run time: %.0fs" % val[(m, ns[-1])][2])
