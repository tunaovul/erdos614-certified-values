#!/usr/bin/env python3
"""cchain.py nmax : chain for the class (no 9-core, 7-cores <=9 edges, 8-cores <=11 edges).
g(n) = max edges in the class; each run uses E = g(n-1)+1 and U_j = g(j) proved by earlier runs."""
import subprocess, sys, os, re, time
nmax=int(sys.argv[1]); here=os.path.dirname(os.path.abspath(__file__))
os.makedirs(here+"/"+os.environ.get("CLOGS","clogs"),exist_ok=True)
g={1:0}
for n in range(2,nmax+1):
    t=time.time()
    out=subprocess.run([here+"/class",str(n),"9",str(g[n-1]+1)]+[str(g[j]) for j in range(1,n)],capture_output=True,text=True).stdout
    open(here+"/"+os.environ.get("CLOGS","clogs")+f"/n{n}.log","w").write(out)
    r=re.search(r"RESULT.*FOUND max_edges=(\d+)",out)
    assert r,out[-800:]
    g[n]=int(r.group(1))
    print(f"n={n} g={g[n]} [{time.time()-t:.1f}s]",flush=True)
