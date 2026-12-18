"""Positive control for the stage-1 tests: on the known 46-edge graph on 22 vertices (K_8 + bridge + subdivided K_{3,3},
REPORT2 7.1) the same necessary conditions, run with (v,E)=(22,46), must not reject any closed 7- or 8-core that really occurs."""
from itertools import combinations
import av2
from av2 import C,P,impossible,exact
from stage1_lib import profile,pc
exact[20,9]=43; av2.P.cache_clear(); av2.gir.cache_clear()
edges=[(i,j) for i in range(8) for j in range(i)]
L=[[1,2,2],[2,2,2],[2,2,2]]; nxt=14
edges.append((0,8))                      # bridge clique -> branch vertex 8
for a in range(3):
    for b in range(3):
        path=[8+a]+[nxt+i for i in range(L[a][b]-1)]+[11+b]; nxt+=L[a][b]-1
        edges+=list(zip(path,path[1:]))
V=nxt; assert V==22 and len(edges)==46
adj=[0]*V
for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
def core(S): return all(bin(adj[i]&S).count("1")>=2 for i in range(V) if S>>i&1)
assert not any(core(sum(1<<i for i in T)) for T in combinations(range(V),9))
print("22-vertex graph: 46 edges, no 9-core (all C(22,9) subsets checked)")
E=46; n=0
for t in (8,7):
    u=V-t
    for T in combinations(range(V),t):
        S=sum(1<<i for i in T)
        if not core(S): continue
        out=[i for i in range(V) if not S>>i&1]
        if any(bin(adj[i]&S).count("1")>=2 for i in out): continue     # not closed
        sub=[sum(1<<T.index(j) for j in T if adj[i]>>j&1) for i in T]
        s=sum(pc[x] for x in sub)//2; l=sum(1 for i in out if adj[i]&S); b=E-s-l
        if C(t)-s<=2*t-7: continue
        I,cov=profile(sub); allp=C(t+1)
        c6=len(cov[6])==allp; c7=(t==7) or len(cov[7])==allp
        assert not any(b>P(u,9-i,3) for i in I if 9-i>=3),(T,s,l)
        assert not impossible(u,b,{9-i for i in I}|{9}),(T,s,l)
        assert not (c7 and (b<l or b>C(u)-C(l))),(T,s,l)
        assert not (c6 and c7 and 2*l>u),(T,s,l)
        n+=1
print("closed sparse 7-/8-cores occurring in it:",n,"- none rejected by the stage-1 conditions")
