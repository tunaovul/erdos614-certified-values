import pickle, math, numpy as np
from cubgen import gen, dedupe
from rank import cycles, solve
L=gen(12); R=dedupe(L,12); print("n=12 candidates",len(L),"iso classes",len(R),flush=True)
data=[]
for E in R:
    cyc=cycles(12,E); A=np.zeros((len(cyc),18))
    for r,c in enumerate(cyc):
        for i in c: A[r,i]=1
    data.append((cyc,A))
rat=sorted(solve(A,np.ones(len(c)),18,integer=False) for c,A in data)
print("rank 7 smallest real W/g:",[round(x,4) for x in rat[:5]],"claimed lower bound 54/17=",round(54/17,4),flush=True)
for g in range(7,31):
    best=min(round(solve(A,np.full(len(c),g),18)) for c,A in data)
    cl=math.ceil(54*g/17)-6
    print(f" g={g}: min order {best-6} claimed bound {cl}","OK" if best-6>=cl else "VIOLATION",flush=True)
