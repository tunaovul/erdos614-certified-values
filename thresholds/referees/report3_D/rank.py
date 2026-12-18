import pickle, sys, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
from cons import H4,H5,H6
res=pickle.load(open("cubic.pkl","rb"))
def cycles(n,E):
    adj={v:[] for v in range(n)}
    out=set()
    for i,(a,b) in enumerate(E):
        if a==b: out.add(frozenset([i])); continue
        adj[a].append((b,i)); adj[b].append((a,i))
    def dfs(start,v,used,vis):
        for (w,i) in adj[v]:
            if i in used: continue
            if w==start and len(used)>=1: out.add(frozenset(used|{i})); continue
            if w in vis or w<start: continue
            dfs(start,w,used|{i},vis|{w})
    for s in range(n): dfs(s,s,frozenset(),{s})
    return sorted(out,key=sorted)
def solve(A,rhs,ne,lb=None,integer=True):
    c=np.ones(ne)
    lbv=np.zeros(ne) if lb is None else lb
    r=milp(c,constraints=LinearConstraint(A,rhs,np.inf),integrality=np.ones(ne) if integer else np.zeros(ne),bounds=Bounds(lbv,np.inf))
    assert r.status==0,r
    return r.fun
def run(n,j,Hf,G0=7,G1=30):
    graphs=res[n]; ne=3*n//2
    data=[]
    for E in graphs:
        cyc=cycles(n,E)
        A=np.zeros((len(cyc),ne))
        for r,c in enumerate(cyc):
            for i in c: A[r,i]=1
        data.append((E,cyc,A))
    # real ratio
    ratios=sorted(solve(A,np.ones(len(cyc)),ne,integer=False) for E,cyc,A in data)
    print(f"rank {j}: {len(graphs)} cubic multigraphs; smallest real W/g: {[round(x,4) for x in ratios[:4]]}")
    worst_un=0; worst_des=0
    for g in range(G0,G1+1):
        target=Hf(g)+j-1
        best=10**9; bestd=10**9; nb=0; ties=[]
        for gi,(E,cyc,A) in enumerate(data):
            w=round(solve(A,np.full(len(cyc),g),ne))
            if w<best: best=w; ties=[gi]
            elif w==best: ties.append(gi)
            if w<=target:   # designated variants only matter if unrooted min <= target
                for e in range(ne):
                    rhs=np.array([g+1 if e in c else g for c in cyc],dtype=float)
                    lb=np.zeros(ne); lb[e]=1
                    wd=round(solve(A,rhs,ne,lb=lb)); bestd=min(bestd,wd)
        print(f" g={g}: min W={best} (order {best-j+1}) claimed order bound {Hf(g)}  designated min order {bestd-j+1 if bestd<10**9 else '>'+str(Hf(g))} claimed {Hf(g)+1}  #extremal kernels {len(ties)}",
              "OK" if best>=target and bestd>=target+1 else "VIOLATION", "sharp" if best==target else "notsharp", "dsharp" if bestd==target+1 else "dnotsharp",flush=True)
if __name__=="__main__":
    if sys.argv[1]=="5": run(8,5,H5)
    else: run(10,6,H6)
