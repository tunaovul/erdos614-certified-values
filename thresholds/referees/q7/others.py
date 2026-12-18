import pickle, numpy as np, sys
from scipy.optimize import milp, LinearConstraint, Bounds
from kern import cycles, cmat
L,res,idx0=pickle.load(open("kres.pkl","rb"))
def T(g): return (10*g+2)//3+(g%2)
def ceil_div(a,b): return -(-a//b)
tot=0; viol=[]; ties={}
cache={}
for g in range(7,71):
    cand=[i for (i,nc,n24,lp) in res if i!=idx0 and ceil_div(n24*g,24)<=T(g)-1]
    for i in cand:
        if i not in cache:
            cyc=cycles(12,L[i]); cache[i]=cmat(cyc,18)
        A=cache[i]
        r=milp(np.ones(18),constraints=LinearConstraint(A,g,np.inf),integrality=np.ones(18),bounds=Bounds(0,np.inf))
        x=np.round(r.x).astype(int); assert (A@x>=g).all() and (x>=0).all()
        wv=int(x.sum()); tot+=1
        # second run: feasibility with sum <= T-1 must be infeasible
        r2=milp(np.zeros(18),constraints=[LinearConstraint(A,g,np.inf),LinearConstraint(np.ones((1,18)),0,T(g)-1)],integrality=np.ones(18),bounds=Bounds(0,np.inf))
        if wv<T(g) or r2.status==0: viol.append((g,i,wv))
        if wv==T(g): ties.setdefault(g,[]).append(i)
    print(g,"T",T(g),"other-kernel candidates (exact packing prune)",len(cand),"ties",len(ties.get(g,[])),flush=True)
print("pairs solved",tot,"violations",viol)
