"""cell.py v E X_1 .. X_{v-1} : prove that no graph on v vertices with E edges avoids a 9-core,
given proved values/upper bounds X_j >= X(j,9) for j < v (needs E - 1 > X_{v-1}, so that minimum degree is >= 2).
Steps (see PROOF.md in this folder):
 1. complete or near-complete 8-core: contraction has v-7 vertices, girth >= 7, E-28+p edges (p missing edges).
 2. near-complete closed 7-core: contraction has v-6 vertices, girth >= 7, at least E-21 edges.
 3. sparse closed cores: gstage1 gives caps for 7- and 8-cores.
 4. exhaustive class search with these caps."""
import sys,subprocess,os,re
import gstage1
here=os.path.dirname(os.path.abspath(__file__))
v,E=int(sys.argv[1]),int(sys.argv[2]); X=list(map(int,sys.argv[3:])); assert len(X)==v-1
assert E-1>X[-1],"minimum degree 2 not available"
ex7={}
for n in range(7,21):
    ex7[n]=int(re.search(r"max_edges=(\d+)",open(here+"/girth%d.log"%n).read()).group(1))
need=E-28
print("cell v=%d E=%d"%(v,E))
if need>ex7[v-7]:
    print("  1. 8-core with >=19 edges: contraction needs >= %d edges on %d vertices, girth>=7 allows %d: excluded"%(need,v-7,ex7[v-7]))
else:
    assert need==ex7[v-7],"near-complete case not decided by edge count"
    cand=subprocess.run([sys.executable,"-B",here+"/buildK8.py",str(v-7),str(need)],capture_output=True,text=True,cwd=here)
    assert cand.returncode==0,cand.stderr      # a crash must not look like "0 candidates" (referee, F1)
    res=subprocess.run([here+"/verify9"],input=cand.stdout,capture_output=True,text=True).stdout
    nl=len(cand.stdout.splitlines()); bad=res.count("BAD"); assert bad==nl and "OK" not in res,(nl,bad)
    print("  1. 8-core with >=19 edges: p=0 forced (%d = max for girth>=7 on %d vertices); %s; %d candidates K_8+G, all contain a 9-core: excluded"%(need,v-7,cand.stderr.strip(),nl))
assert E-21>ex7[v-6]
print("  2. closed 7-core with >=14 edges: contraction needs >= %d edges on %d vertices, girth>=7 allows %d: excluded"%(E-21,v-6,ex7[v-6]))
c8,c7=gstage1.run(v,E)
log=here+"/class_%d_%d.log"%(v,E)
out=subprocess.run([here+"/class5",str(v),"9",str(E)]+[str(x) for x in X],capture_output=True,text=True,env=dict(os.environ,CAP7=str(c7),CAP8=str(c8))).stdout
open(log,"w").write(out)
assert "RESULT n=%d m=9 E=%d : NONE"%(v,E) in out,out[-400:]
print("  4. class search with CAP7=%d CAP8=%d: NONE  -> X(%d,9) <= %d"%(c7,c8,v,E-1))
