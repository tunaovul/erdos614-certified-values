import pickle, numpy as np, sys, itertools
from fractions import Fraction
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from kern import cycles, cmat
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from k0 import solve_int
L,res,idx0=pickle.load(open("kres.pkl","rb"))
i1=[i for (i,nc,n24,lp) in res if n24==81][0]
E=L[i1]; cyc=cycles(12,E); A=cmat(cyc,18); nc=len(cyc)
print("kernel 1:",E,"cycles",nc)
# which cycles can be positive in an optimal dual (sum y = 27/8, loads <= 1)?
pos=[]
base=dict(A_ub=A.T,b_ub=np.ones(18),A_eq=np.ones((1,nc)),b_eq=[27/8],bounds=[(0,None)]*nc,method="highs")
sols=[]
for j in range(nc):
    c=np.zeros(nc); c[j]=-1
    r=linprog(c,**base)
    if r.status==0 and -r.fun>1e-7: pos.append(j); sols.append(r.x)
print("cycles that can be positive:",len(pos))
# try small denominators: integer packing with cap 8q, 27q cycles, maximizing support via MILP
for q in (1,2,3):
    cap=8*q
    # variables y (int), z (binary, z<=y)
    n=nc
    c=np.concatenate([np.zeros(n),-np.ones(n)])
    cons=[LinearConstraint(np.hstack([A.T,np.zeros((18,n))]),-np.inf,cap),
          LinearConstraint(np.hstack([np.ones((1,n)),np.zeros((1,n))]),27*q,27*q),
          LinearConstraint(np.hstack([-np.eye(n),np.eye(n)]),-np.inf,0)]
    r=milp(c,constraints=cons,integrality=np.ones(2*n),bounds=Bounds(np.zeros(2*n),np.concatenate([np.full(n,np.inf),np.ones(n)])))
    if r.status!=0: print("q",q,"no packing"); continue
    y=[int(round(v)) for v in r.x[:n]]
    load=[sum(y[j] for j in range(n) if e in cyc[j]) for e in range(18)]
    assert sum(y)==27*q and max(load)<=cap and min(y)>=0
    supp=[j for j in range(n) if y[j]>0]
    Ms=[[1 if e in cyc[j] else 0 for e in range(18)] for j in supp]
    print("q",q,"support",len(supp),"rank",np.linalg.matrix_rank(np.array(Ms)),"loads",load,"y",[y[j] for j in supp])
    pickle.dump((E,cyc,y,load,cap),open(f"k1_q{q}.pkl","wb"))
