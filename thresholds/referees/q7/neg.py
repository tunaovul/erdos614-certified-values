# Referee: k = 7, 8, 10, 14: is there a rank-7 attachment at N = H7?  One MILP per kernel (and per marked edge),
# with a binary per cycle for the disjunction len <= k+1 or len >= k+3 (no lazy branching).
import pickle, numpy as np, sys
from scipy.optimize import milp, LinearConstraint, Bounds
from kern import cycles, cmat
L,res,idx0=pickle.load(open("kres.pkl","rb"))
def T(g): return (10*g+2)//3+(g%2)
def cd(a,b): return -(-a//b)
def feas(A,cycs,k,Wmax,e=None,lb=0):
    nc=len(cycs); M=Wmax
    lo=np.array([k+1 if (e is not None and e in c) else k for c in cycs],float)
    # variables: 18 lengths, nc binaries.  len(C) - (k+3-lo_C) b_C >= lo_C ;  len(C) - M b_C <= k+1
    C1=np.hstack([A,-np.diag(k+3-lo)]); C2=np.hstack([A,-M*np.eye(nc)])
    C3=np.hstack([np.ones((1,18)),np.zeros((1,nc))])
    lbv=np.zeros(18+nc); ubv=np.concatenate([np.full(18,np.inf),np.ones(nc)])
    lbv[:18]=lb
    if e is not None: lbv[e]=max(1,lb)
    r=milp(np.concatenate([np.ones(18),np.zeros(nc)]),constraints=[LinearConstraint(C1,lo,np.inf),LinearConstraint(C2,-np.inf,k+1),LinearConstraint(C3,0,Wmax)],integrality=np.ones(18+nc),bounds=Bounds(lbv,ubv))
    if r.status==2: return None
    assert r.status==0,r.status
    x=np.round(r.x[:18]).astype(int); Lc=(A@x).astype(int)
    assert (Lc>=lo).all() and (Lc!=k+2).all() and x.sum()<=Wmax and (x>=0).all()
    return x
if __name__=="__main__":
    for k in [int(a) for a in sys.argv[1:]]:
        Tk=T(k); nb=ni=0; hits=[]
        for (i,ncyc,n24,lp) in res:
            lbW=cd(n24*k,24) if i!=idx0 else cd(10*k,3)
            if lbW>Tk+1: continue
            cyc=cycles(12,L[i]); A=cmat(cyc,18)
            if lbW<=Tk:
                nb+=1; x=feas(A,cyc,k,Tk)
                if x is not None: hits.append(("bridge",i,None,list(x)))
            for e in range(18):
                ni+=1; x=feas(A,cyc,k,Tk+1,e=e)
                if x is not None: hits.append(("ident",i,e,list(x))); break
        print(f"k={k}: T={Tk}, H7={Tk-6}; bridge MILPs {nb}, ident MILPs {ni}; attachments at N=H7 found: {len(hits)}",hits[:2],flush=True)
