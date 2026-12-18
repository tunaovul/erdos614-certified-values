"""Stage 1 for X(21,9)<=44.  Hypothesis: H has 21 vertices, exactly 45 edges, no 9-core (so min degree >= 2).
Claim F: every 8-core of H has <= 11 edges and every 7-core has <= 9 edges.
Input: all8.txt = every graph on <= 8 vertices up to isomorphism (dumped by exact0; counts 1044 / 12346 checked),
       girth14.log = all girth>=7 graphs on 14 vertices with >= 17 edges.
Uses from verify2.py (refereed; copy av2.py): table bounds P, gir, impossible.  Mark/core profiles are recomputed here."""
import sys
import av2
from av2 import C,P,impossible,exact
from collections import Counter
exact[20,9]=43            # refereed cell (REPORT2 section 8); only consulted via P(.,9), which is never called below
av2.P.cache_clear(); av2.gir.cache_clear()
E=45
from stage1_lib import profile,decode,pc
graphs={7:[],8:[]}
for line in open("all8.txt"):
    a=line.split(); n=int(a[0])
    if n in graphs: graphs[n].append(decode(n,[int(x,16) for x in a[1:]]))
assert len(graphs[7])==1044 and len(graphs[8])==12346   # known numbers of graphs on 7 and 8 vertices
stats=Counter(); surv=Counter()
for t in (8,7):
    u=21-t; allp=C(t+1)
    for adj in graphs[t]:
        if min(pc[x] for x in adj)<2: continue
        s=sum(pc[x] for x in adj)//2; p=C(t)-s
        I,cov=profile(adj)
        if p<=2*t-7:
            # growth lemma of REPORT2 2.4, re-verified graph by graph: cores of all orders 3..t, marks for 4..t-1 (3 if p<=t-3)
            assert I>=set(range(3,t+1))
            for r in range(4,t): assert len(cov[r])==allp
            if p<=t-3: assert len(cov[3])==allp
            stats['dense t=%d'%t]+=1
            continue        # excluded by the contraction argument (section 2 of the report)
        c6=len(cov[6])==allp; c7=(t==7) or len(cov[7])==allp    # for t=7 the 7-set is S itself
        alive=[]
        for l in range(u+1):
            b=E-s-l
            if b<0 or b>C(u): continue
            if any(b>P(u,9-i,3) for i in I if 9-i>=3): continue
            if impossible(u,b,{9-i for i in I}|{9}): continue
            if c7 and (b<l or b>C(u)-C(l)): continue
            if c6 and c7 and 2*l>u: continue
            alive.append(l)
        stats['sparse t=%d'%t]+=1
        if alive: surv[t,s]+=1
print(dict(stats))
print("surviving (t,s): number of isomorphism types:",sorted(surv.items()))
assert all((t==8 and s<=11) or (t==7 and s<=9) for t,s in surv)
# girth facts for the dense case
fin=[l.split() for l in open("girth14.log") if l.startswith("FINAL")]
assert fin and all(int(a[1])==17 for a in fin)
res=[l for l in open("girth14.log") if l.startswith("RESULT")][0]
assert "max_edges=17" in res
def on7cycle(adj,z):
    n=len(adj)
    def dfs(x,seen,d):
        if d==7: return bool(adj[x]>>z&1)
        return any(dfs(y,seen|1<<y,d+1) for y in range(n) if adj[x]>>y&1 and not seen>>y&1)
    return dfs(z,1<<z,1)
for a in fin:
    adj=[int(x,16) for x in a[2:]]
    assert len(adj)==14 and all(on7cycle(adj,z) for z in range(14))
print("girth>=7 on 14 vertices: max 17 edges;",len(fin),"labelled 17-edge graphs, every vertex on a 7-cycle")
print("STAGE 1 OK: 8-cores have <=11 edges, closed 7-cores <=9 edges")
