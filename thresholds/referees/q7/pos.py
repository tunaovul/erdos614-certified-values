import numpy as np, sys
from neg import feas, T
from kern import cycles, cmat
from cons import E, whole, core_counts, brute, H7, subdivision
cyc=cycles(12,E); A=cmat(cyc,18)
for k in (7,8,10,14):
    out=[]
    x=feas(A,cyc,k,T(k)+1,lb=1)
    if x is not None:
        adj,paths=subdivision(list(x))
        for wv in sorted(adj):
            G,N=whole(k,list(x),"bridge",None,wv); assert N==H7(k)+1
            cc=core_counts(G,k,k+3); assert cc[k+2]==0,(k,wv)
        out.append(("bridge",list(map(int,x)),"all %d bridge positions: 0 cores of order k+2"%len(adj)))
        if k<=8:
            G,N=whole(k,list(x),"bridge",None,0); out.append(brute(G,k+2,f"pos{k}b")[1])
    for e in range(18):
        import neg
        # internal vertex needs length >= 2 on e
        nc=len(cyc)
        xi=None
        # reuse feas with e marked, then require x[e]>=2 by trying; simple approach: lb vector
        lbv=np.ones(18); lbv[e]=2
        from scipy.optimize import milp, LinearConstraint, Bounds
        Wmax=T(k)+2; lo=np.array([k+1 if e in c else k for c in cyc],float)
        C1=np.hstack([A,-np.diag(k+3-lo)]); C2=np.hstack([A,-Wmax*np.eye(nc)]); C3=np.hstack([np.ones((1,18)),np.zeros((1,nc))])
        r=milp(np.concatenate([np.ones(18),np.zeros(nc)]),constraints=[LinearConstraint(C1,lo,np.inf),LinearConstraint(C2,-np.inf,k+1),LinearConstraint(C3,0,Wmax)],integrality=np.ones(18+nc),bounds=Bounds(np.concatenate([lbv,np.zeros(nc)]),np.concatenate([np.full(18,np.inf),np.ones(nc)])))
        if r.status==0:
            xi=np.round(r.x[:18]).astype(int)
            for pos in range(1,xi[e]):
                G,N=whole(k,list(xi),"ident",e,pos); assert N==H7(k)+1
                cc=core_counts(G,k,k+3); assert cc[k+2]==0
            out.append(("ident",e,list(map(int,xi)),"0 cores of order k+2"))
            if k<=8: G,N=whole(k,list(xi),"ident",e,1); out.append(brute(G,k+2,f"pos{k}i")[1])
            break
    print(f"k={k}: H7+1={H7(k)+1}:",out,flush=True)
