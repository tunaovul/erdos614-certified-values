# Kernel 0 (Heawood minus an edge): exact proof of min W = T(g) for all g, by referee.
# Uses only: the 20 tight cycles (w-length 6) cover each unit of w exactly 6 times.
import itertools, math, sys
from fractions import Fraction
from kern import cycles
E=[(0,1),(0,2),(0,3),(1,4),(1,5),(2,6),(2,7),(3,8),(3,9),(4,6),(4,8),(5,7),(5,9),(6,10),(7,11),(8,11),(9,10),(10,11)]
w=[2]+[1]*16+[2]
cyc=cycles(12,E)
from collections import Counter
wl=[sum(w[i] for i in c) for c in cyc]
print("cycles:",len(cyc),"w-length histogram",sorted(Counter(wl).items()))
tight=[c for c,l in zip(cyc,wl) if l==6]
cov=[sum(1 for c in tight if e in c) for e in range(18)]
print("tight cycles",len(tight),"edge coverage",cov, "coverage == 6/w... i.e. 6 per unit:",all(cov[e]*1==6*1 if w[e]==1 else cov[e]==6 for e in range(18)))
# NOTE coverage: each kernel edge lies in cov[e] tight cycles. sum_C d(C) = sum_e cov[e] d_e.
# Heawood check: subdivide, compare with Heawood graph minus an edge
import networkx as nx
G=nx.Graph(); nxt=12
for (a,b),l in zip(E,w):
    p=[a]+[nxt+i for i in range(l-1)]+[b]; nxt+=l-1; nx.add_path(G,p)
H=nx.heawood_graph(); e0=list(H.edges())[0]; H.remove_edge(*e0)
print("isomorphic to Heawood minus an edge:",nx.is_isomorphic(G,H),G.number_of_nodes(),G.number_of_edges(),"girth",nx.girth(G))
# ---- exact integer solvability of M d = b (M = 20x18 incidence of tight cycles), via integer row-echelon (Hermite-like)
M=[[1 if e in c else 0 for e in range(18)] for c in tight]
def solve_int(M,bs):
    """return list of booleans: M d = b solvable over Z, for each b in bs. Column-operations Smith-free method:
    compute unimodular U with M U = H (column HNF, lower-trapezoidal); M d=b solvable iff forward substitution integral."""
    r=len(M); c=len(M[0])
    Hm=[row[:] for row in M]
    piv=[]; col=0
    for row in range(r):
        if col>=c: break
        # gcd-reduce entries Hm[row][col:] by column operations
        while True:
            nz=[j for j in range(col,c) if Hm[row][j]!=0]
            if len(nz)<=1: break
            j0=min(nz,key=lambda j:abs(Hm[row][j]))
            for j in nz:
                if j==j0: continue
                q=Hm[row][j]//Hm[row][j0]
                if q:
                    for i in range(r): Hm[i][j]-=q*Hm[i][j0]
        nz=[j for j in range(col,c) if Hm[row][j]!=0]
        if nz:
            j0=nz[0]
            if j0!=col:
                for i in range(r): Hm[i][col],Hm[i][j0]=Hm[i][j0],Hm[i][col]
            piv.append((row,col)); col+=1
    out=[]
    for b in bs:
        y=[Fraction(0)]*c; ok=True; pi=0; rowpiv=dict(piv)
        for row in range(r):
            s=sum(Hm[row][j]*y[j] for j in range(c))
            if row in rowpiv:
                j=rowpiv[row]; y[j]=Fraction(b[row]-s,Hm[row][j])   # s excludes y[j]=0 so far
                if y[j].denominator!=1: ok=False;break
            else:
                if s!=b[row]: ok=False;break
        out.append(ok)
    return out,len(piv)
def T(g): return (10*g+2)//3+(g%2)
from kern import pack
n6,y,load=pack(cyc,6); assert n6==20 and all(l==6 for l in load)
supp=[(c,yc) for c,yc in zip(cyc,y) if yc>0]
assert all(sum(w[i] for i in c)==6 for c,_ in supp)
print("packing support:",len(supp),"multiplicities",[yc for _,yc in supp])
Ms=[[1 if e in c else 0 for e in range(18)] for c,_ in supp]; ys=[yc for _,yc in supp]
# exact identity: sum_C y_C d(C) = 6 sum_e d_e  (loads all 6)
others=[c for c in tight if c not in [cc for cc,_ in supp]]
def slackvecs(budget,r):
    # all s>=0 on support with sum y s <= budget and (20r+sum y s) % 6 == 0
    n=len(ys); out=[]
    def rec(i,left,cur):
        if i==n:
            used=budget-left
            if (20*r+used)%6==0: out.append(cur[:])
            return
        for v in range(0,left//ys[i]+1):
            cur.append(v); rec(i+1,left-v*ys[i],cur); cur.pop()
    rec(0,budget,[]); return out
for r in range(6):
    target=T(r); budget=6*(target-1)-20*r
    sv=slackvecs(budget,r) if budget>=0 else []
    bs=[[r+si for si in s_] for s_ in sv]
    res,rank=solve_int(Ms,bs) if bs else ([],None)
    print(f"r={r}: target {target}; budget for sum y*s: {budget}; slack vectors {len(bs)}; integrally solvable on support: {sum(res)} (rank {rank})")
