# shared helpers for the stage-7 study (Erdos 614).  Uses cubgen.py from ../referees/report3_D.
import sys, os, math, pickle
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE,"..","referees","report3_D"))
def H7(g): return math.ceil(10*g/3 - 1e-9) - 6 + (g%2)
def H7i(g): return (10*g+2)//3 - 6 + (g%2)
def H6(g): return 3*g-5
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
def cmat(cyc,ne):
    A=np.zeros((len(cyc),ne))
    for r,c in enumerate(cyc):
        for i in c: A[r,i]=1
    return A
def solve(A,rhs,ne,lb=None,integer=True,full=False):
    c=np.ones(ne)
    lbv=np.zeros(ne) if lb is None else lb
    r=milp(c,constraints=LinearConstraint(A,rhs,np.inf),integrality=np.ones(ne) if integer else np.zeros(ne),bounds=Bounds(lbv,np.inf))
    if r.status!=0: return (None,None) if full else None
    return (r.fun,r.x) if full else r.fun
def load(n):
    f=os.path.join(HERE,f"cubic{n}.pkl")
    if os.path.exists(f): return pickle.load(open(f,"rb"))
    from cubgen import gen, dedupe
    R=dedupe(gen(n),n); pickle.dump(R,open(f,"wb")); return R
