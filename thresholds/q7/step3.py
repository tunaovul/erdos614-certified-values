# Kernel 0 (ratio 10/3): identify as Heawood minus an edge; residue ILPs using only the tight cycles.
from common import *
import networkx as nx
from fractions import Fraction
data=pickle.load(open(os.path.join(HERE,"rank7data.pkl"),"rb"))
for idx in (0,1):
    rat,E,cyc=data[idx]; A=cmat(cyc,18)
    f,x=solve(A,np.ones(len(cyc)),18,integer=False,full=True)
    print("kernel",idx,"ratio",f,"edges",E)
    print(" an optimal real solution x*",np.round(x*24,3),"(units of g/24)")
rat,E,cyc=data[0]; A=cmat(cyc,18)
# integer solution at g=6: W=20
f,x=solve(A,np.full(len(cyc),6),18,full=True); w=np.round(x).astype(int); print("g=6 integer optimum",f,w)
# is the solution unique? try: minimise/maximise each coordinate subject to W=20
for e in range(18):
    lo=milp(np.eye(18)[e],constraints=[LinearConstraint(A,6,np.inf),LinearConstraint(np.ones((1,18)),20,20)],integrality=np.ones(18),bounds=Bounds(0,np.inf)).fun
    hi=-milp(-np.eye(18)[e],constraints=[LinearConstraint(A,6,np.inf),LinearConstraint(np.ones((1,18)),20,20)],integrality=np.ones(18),bounds=Bounds(0,np.inf)).fun
    print(e,E[e],lo,hi,end=" ; ")
print()
# build subdivision and compare with Heawood minus an edge
G=nx.Graph(); nxt=12
for (a,b),l in zip(E,w):
    p=[a]+[nxt+i for i in range(l-1)]+[b]; nxt+=l-1
    nx.add_path(G,p)
Hw=nx.heawood_graph(); Hw.remove_edge(*list(Hw.edges())[0])
print("subdivision (w) isomorphic to Heawood minus an edge:",nx.is_isomorphic(G,Hw), G.number_of_nodes(),G.number_of_edges())
L=A@w
tight=[c for c,l in zip(cyc,L) if l==6]; print("cycles of w-length 6:",len(tight),"length histogram",sorted(__import__('collections').Counter(L.astype(int)).items()))
At=cmat(tight,18)
pickle.dump((E,w,cyc,tight),open(os.path.join(HERE,"heawood_kernel.pkl"),"wb"))
print("residue ILPs with d free integers, tight cycles only: min sum d  s.t. d(C) >= r")
for r in range(0,6):
    res=milp(np.ones(18),constraints=LinearConstraint(At,r,np.inf),integrality=np.ones(18),bounds=Bounds(-np.inf,np.inf))
    lp=milp(np.ones(18),constraints=LinearConstraint(At,r,np.inf),integrality=np.zeros(18),bounds=Bounds(-np.inf,np.inf))
    target=(10*r+2)//3+(r%2)
    print(f" r={r}: status {res.status} ILP min {res.fun} LP {lp.fun} target {target}")
    best=10**9
    for e in range(18):
        rhs=np.array([r+1 if e in c else r for c in tight],float)
        rd=milp(np.ones(18),constraints=LinearConstraint(At,rhs,np.inf),integrality=np.ones(18),bounds=Bounds(-np.inf,np.inf))
        best=min(best,rd.fun if rd.status==0 else -10**9)
    print(f"      designated (min over e): {best}  target {target+1}")
