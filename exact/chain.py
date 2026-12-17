#!/usr/bin/env python3
"""chain.py m nmax [start_n U_1..U_{start_n-1}]
Self-contained chain: for n = m..nmax compute ex*(n,m) with ./exact, using only upper bounds
proved by earlier runs of the chain (U_j = C(j,2) for j < m).  Each run uses E = ex*(n-1,m)+1
(valid lower bound: add a pendant vertex) and enumerates ALL graphs with >= E edges, so the
reported max is exact.  Logs go to logs/m<m>_n<n>.log, witnesses to certs/."""
import subprocess, sys, os, re, time
m = int(sys.argv[1]); nmax = int(sys.argv[2])
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(here, "logs"), exist_ok=True); os.makedirs(os.path.join(here, "certs"), exist_ok=True)
U = {j: j*(j-1)//2 for j in range(1, m)}
start = m
if len(sys.argv) > 3:
    start = int(sys.argv[3]); vals = list(map(int, sys.argv[4:]))
    assert len(vals) == start-1
    U = {j+1: v for j, v in enumerate(vals)}
SMART = os.environ.get("SMART") == "1"
# SMART=1: first try E = ex*(n-1,m)+2.  If the exhaustive run says NONE, then ex*(n,m) = ex*(n-1,m)+1
# (lower bound: pendant vertex added to the previous certificate; the new certificate is written here and
# must be checked with verify.py like all others).  Otherwise fall back to the plain run.
def run(n, E):
    return subprocess.run([os.path.join(here, os.environ.get("EXACT", "exact")), str(n), str(m), str(E)] + [str(U[j]) for j in range(1, n)],
                         capture_output=True, text=True, timeout=1800).stdout   # <= 30 min per run
for n in range(start, nmax+1):
    t = time.time()
    out = ""
    if SMART and n > m:
        out = run(n, U[n-1] + 2)
        if "NONE" in out and "RESULT" in out:
            ex = U[n-1] + 1; U[n] = ex
            open(os.path.join(here, "logs", f"m{m}_n{n}.log"), "w").write(out)
            prev = open(os.path.join(here, "certs", f"H_n{n-1}_m{m}_e{U[n-1]}.txt")).read().strip()
            edges = prev.split(":")[1].strip()
            open(os.path.join(here, "certs", f"H_n{n}_m{m}_e{ex}.txt"), "w").write(f"WITNESS n={n} m={m} edges={ex} : {edges} 0-{n-1}\n")
            print(f"m={m} k={m-2} n={n}: ex*={ex}  f({n},{m-2})={n*(n-1)//2-ex}  [{time.time()-t:.1f}s, E=ex*+1 run: NONE; pendant certificate]", flush=True)
            continue
    if "FOUND" not in out:
        out = run(n, U[n-1] + 1)
    open(os.path.join(here, "logs", f"m{m}_n{n}.log"), "w").write(out)
    r = re.search(r"RESULT.*FOUND max_edges=(\d+)", out)
    assert r, out[-500:]
    ex = int(r.group(1)); U[n] = ex
    for line in out.splitlines():
        if line.startswith(f"WITNESS") and f"edges={ex} " in line:
            open(os.path.join(here, "certs", f"H_n{n}_m{m}_e{ex}.txt"), "w").write(line + "\n")
    k = m-2
    print(f"m={m} k={k} n={n}: ex*={ex}  f({n},{k})={n*(n-1)//2-ex}  [{time.time()-t:.1f}s]", flush=True)
