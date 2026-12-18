"""Independent check of the class maxima g(7), g(8) (and g(n), n<=6) by filtering the complete list of graphs on <=8 vertices."""
from itertools import combinations
from stage1_lib import decode,pc
best={}
for line in open("all8.txt"):
    a=line.split(); n=int(a[0]); adj=decode(n,[int(x,16) for x in a[1:]])
    ok=True
    for sz,cap in ((7,9),(8,11)):
        for T in combinations(range(n),sz):
            S=sum(1<<i for i in T); ds=[pc[adj[i]&S] for i in T]
            if min(ds)>=2 and sum(ds)>2*cap: ok=False
    if ok: best[n]=max(best.get(n,0),sum(pc[x] for x in adj)//2)
print("class maxima from the full list:",best)
import re
for n in range(2,9):
    g=int(re.search(r"max_edges=(\d+)",open("clogs/n%d.log"%n).read()).group(1))
    assert g==best[n],(n,g,best[n])
print("agrees with class.c chain for n=2..8")
