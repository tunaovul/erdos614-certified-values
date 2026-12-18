"""All graphs H = K_8 + G' where the contraction of K_8 is a given girth>=7 graph with n vertices and e edges and
contraction vertex z on no 7-cycle: every assignment of the neighbours of z to clique vertices (set partitions).
Output one graph per line for verify9."""
import sys
from zcheck import scan
def partitions(k,maxb=8):
    def rec(i,blocks):
        if i==k: yield list(blocks); return
        for b in range(min(max(blocks,default=-1)+2,maxb)):
            yield from rec(i+1,blocks+[b])
    yield from rec(0,[])
n,e=int(sys.argv[1]),int(sys.argv[2])
tot,good=scan(n,e); cnt=0
for adj,zs in good:
    for z in zs:
        others=[v for v in range(n) if v!=z]; idx={v:i for i,v in enumerate(others)}
        base=[(idx[i],idx[j]) for i in others for j in others if j<i and adj[i]>>j&1]
        nb=[v for v in others if adj[z]>>v&1]
        cl=list(range(n-1,n+7))
        cliq=[(a,b) for x,a in enumerate(cl) for b in cl[:x]]
        for P in partitions(len(nb)):
            ed=base+cliq+[(idx[v],cl[P[i]]) for i,v in enumerate(nb)]
            print(n+7,len(ed)," ".join("%d-%d"%p for p in ed)); cnt+=1
print("graphs with z:",len(good),"of",tot,"; candidates written:",cnt,file=sys.stderr)
