# Independent verification of the progression rows: build the actual simple graph (no use of the kernel cycle list),
# enumerate all cycles with networkx, and check: order, girth >= k, no (k+2)-cycle, all core orders of the
# subdivision avoid k+2 (unions of cycles), identification condition.  Then the symbolic progression test.
from common import *
import networkx as nx, itertools
E,w,rows=pickle.load(open(os.path.join(HERE,"rows.pkl"),"rb"))
def build(E,x):
    G=nx.Graph(); nxt=12; paths=[]
    for (a,b),l in zip(E,x):
        assert l>=1
        p=[a]+[nxt+i for i in range(l-1)]+[b]; nxt+=l-1
        nx.add_path(G,p); paths.append(p)
    assert G.number_of_edges()==sum(x)   # simple, no merged edges
    return G,paths
def check(k,mode,e,x):
    G,paths=build(E,x)
    v=G.number_of_nodes(); assert G.number_of_edges()-v+1==7 and nx.is_connected(G)
    N = v if mode=="bridge" else v-1
    assert N==H7i(k),(k,N,H7i(k))
    cyc=[c for c in nx.simple_cycles(G)]
    lens=[len(c) for c in cyc]
    assert min(lens)>=k and (k+2) not in lens
    if mode=="ident":
        z=paths[e][1]; assert G.degree(z)==2
        assert all(len(c)>=k+1 for c in cyc if z in c)
    # cores of rank >= 2: order >= ceil(3k/2)-1 > k+2 for k>=7 (REPORT2 (5)); double-check the smallest directly:
    # smallest rank-2 core = min over pairs of cycles sharing a vertex or not of |union|
    sets=[frozenset(c) for c in cyc]; m2=10**9
    for a,b in itertools.combinations(sets,2):
        u=len(a|b)
        if u<m2: m2=u
    assert m2>k+2,(k,m2)
    return len(cyc),min(lens),m2
tot=0
for r,(k0,mode,e,x) in sorted(rows.items()):
    x=np.array(x); a=0
    while k0+6*a<=150:
        k=k0+6*a; info=check(k,mode,e,x+a*np.array(w)); tot+=1; a+=1
    print(f"residue {r}: k0={k0} {mode} verified by explicit graphs for k={k0},{k0+6},...,{k} (last: cycles {info[0]}, girth {info[1]}, least 2-cycle union {info[2]})",flush=True)
# symbolic progression test (all a >= 0): for every kernel cycle C, h=len-k0, Delta=w(C)-6
import importlib
for r,(k0,mode,e,x) in sorted(rows.items()):
    G,paths=build(E,x)
    # kernel cycles from an independent enumeration on the kernel multigraph via common.cycles
    cyc=cycles(12,E); ok=True
    for c in cyc:
        h=sum(x[i] for i in c)-k0; D=sum(w[i] for i in c)-6
        ok&= h>=0 and h!=2 and D>=0 and (D==0 or all(h+a*D!=2 for a in range(0,3)))
        if mode=="ident" and e in c: ok&= h>=1
    if mode=="ident": ok&= x[e]>=2
    print(f"residue {r}: progression inequalities hold for all a>=0:",ok)
print("explicit graphs verified:",tot)
