import pickle, numpy as np, math, sys
from fractions import Fraction
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
from gen import canon_inv, iso
def cycles(n,E):
    # all cycles of a multigraph as frozensets of edge indices (own implementation: rooted at least edge index)
    out=set(); m=len(E)
    inc=[[] for _ in range(n)]
    for i,(a,b) in enumerate(E):
        if a==b: out.add(frozenset([i]))
        else: inc[a].append((i,b)); inc[b].append((i,a))
    for i,(a,b) in enumerate(E):
        if a==b: continue
        # cycles whose minimum edge index is i: paths from b to a using edges > i
        stack=[(b,frozenset([i]),frozenset([b]))]
        while stack:
            v,used,vis=stack.pop()
            for (j,w) in inc[v]:
                if j<=i or j in used: continue
                if w==a: out.add(used|{j}); continue
                if w in vis: continue
                stack.append((w,used|{j},vis|{w}))
    return sorted(out,key=sorted)
def cmat(cyc,ne):
    A=np.zeros((len(cyc),ne))
    for r,c in enumerate(cyc):
        for i in c: A[r,i]=1
    return A
def pack(cyc,cap,ne=18):
    A=cmat(cyc,ne).T
    r=milp(-np.ones(len(cyc)),constraints=LinearConstraint(A,-np.inf,cap),integrality=np.ones(len(cyc)),bounds=Bounds(0,np.inf))
    y=[int(round(t)) for t in r.x]; load=[0]*ne
    for yc,c in zip(y,cyc):
        assert yc>=0
        for e in c: load[e]+=yc
    assert max(load)<=cap
    return sum(y),y,load
if __name__=="__main__":
    L=pickle.load(open("mykernels.pkl","rb"))[12]
    K0=[(0,1),(0,2),(0,3),(1,4),(1,5),(2,6),(2,7),(3,8),(3,9),(4,6),(4,8),(5,7),(5,9),(6,10),(7,11),(8,11),(9,10),(10,11)]
    k0key,k0s=canon_inv(12,K0)
    res=[]; idx0=None
    for i,E in enumerate(L):
        cyc=cycles(12,E)
        key,s=canon_inv(12,E)
        if key==k0key and iso(12,E,s,K0,k0s): idx0=i
        n24,y,load=pack(cyc,24)
        lp=linprog(np.ones(18),A_ub=-cmat(cyc,18),b_ub=-np.ones(len(cyc)),bounds=[(0,None)]*18,method="highs").fun
        res.append((i,len(cyc),n24,lp))
    print("kernel0 index in my list:",idx0)
    below=[r for r in res if r[2]<81]
    print("kernels with fewer than 81 cycles at cap 24:",below)
    from collections import Counter
    print("smallest LP ratios:",sorted(Counter(round(r[3],5) for r in res).items())[:6])
    print("smallest packing counts/24:",sorted(Counter(r[2] for r in res).items())[:6])
    cyc=cycles(12,L[idx0]); n6,y,load=pack(cyc,6); print("kernel0 cap 6:",n6,"loads",load,"#cycles",len(cyc))
    pickle.dump((L,res,idx0),open("kres.pkl","wb"))
