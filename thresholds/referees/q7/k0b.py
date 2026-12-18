import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import k0
from k0 import *
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction
At=np.array(M,float)   # 20 x 18 tight-cycle incidence
# maximise t s.t. y_C >= t, At^T y = 6 (each edge load 6)
c=np.zeros(21); c[-1]=-1
Aeq=np.hstack([At.T,np.zeros((18,1))]); beq=np.full(18,6.0)
Aub=np.hstack([-np.eye(20),np.ones((20,1))]); bub=np.zeros(20)
res=linprog(c,A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=[(0,None)]*21,method="highs")
yf=res.x[:20]; print("max-min y:",res.x[-1])
for den in (1,2,3,4,6,12,24):
    y=[Fraction(round(v*den),den) for v in yf]
    if all(sum(y[i] for i in range(20) if M[i][e])==6 for e in range(18)) and all(v>0 for v in y): break
else: raise SystemExit("no rational y")
print("exact y (all positive, all loads 6):",[str(v) for v in y],"sum",sum(y))
import numpy.linalg as la
print("rank of 20x18 tight matrix:",la.matrix_rank(At))
def slackvecs(budget,r):
    out=[]
    def rec(i,left,cur):
        if i==20:
            if (20*r+(budget-left))%6==0: out.append(cur[:])
            return
        v=0
        while v*y[i]<=left:
            cur.append(v); rec(i+1,left-v*y[i],cur); cur.pop(); v+=1
    rec(0,Fraction(budget),[]); return out
for r in range(6):
    target=T(r); budget=6*(target-1)-20*r
    if budget<0: print(f"r={r}: sum d >= 10r/3 > target-1 already"); continue
    sv=slackvecs(budget,r); bs=[[r+si for si in s_] for s_ in sv]
    res,rank=solve_int(M,bs)
    print(f"r={r}: target {target}: slack vectors on all 20 tight cycles with sum y*s <= {budget}: {len(bs)}; integer solutions d: {sum(res)}")
