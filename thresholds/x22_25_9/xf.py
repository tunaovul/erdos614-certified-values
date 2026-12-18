"""xf.py F nmax : exact maxima X_F(n) = max edges on n vertices with no core of order in F + {9}, F a subset of {3,..,8}
given as a string of digits ("0" for the empty set).  Self-contained chain: each run uses E = X_F(n-1)+1 (a leaf keeps the class)
and cutoffs proved by the earlier runs.  Writes xf/F<F>.txt with the values."""
import subprocess,sys,os,re
F=sys.argv[1]; nmax=int(sys.argv[2]); here=os.path.dirname(os.path.abspath(__file__))
os.makedirs(here+"/xf",exist_ok=True)
env=dict(os.environ,CAP7="999",CAP8="999")
for c in F:
    if c!="0": env["CAP"+c]="-1"
g={1:0}
for n in range(2,nmax+1):
    out=subprocess.run([here+"/class",str(n),"9",str(g[n-1]+1)]+[str(g[j]) for j in range(1,n)],capture_output=True,text=True,env=env).stdout
    r=re.search(r"RESULT.*FOUND max_edges=(\d+)",out); assert r,out[-600:]
    g[n]=int(r.group(1))
    open(here+"/xf/F%s.txt"%F,"w").write(" ".join(str(g[j]) for j in range(1,n+1))+"\n")
