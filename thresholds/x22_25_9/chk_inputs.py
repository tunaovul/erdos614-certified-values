"""Independent checks of the inputs of the split.
(a) X_F(n), n <= 8, for all 15 nonempty F in {3,4,5,6}: direct filter over the complete list of graphs on <= 8 vertices.
(b) growth lemma for every dense graph (p <= 2t-7) on t = 8, 7 vertices with min degree >= 2: cores of all orders 3..t,
    every mark pair supported at sizes 4..t-1, and at size 3 when p <= t-3."""
from itertools import combinations
from stage1_lib import profile,decode,pc
C=lambda n:n*(n-1)//2
G={}
for line in open("all8.txt"):
    a=line.split(); n=int(a[0]); G.setdefault(n,[]).append(decode(n,[int(x,16) for x in a[1:]]))
assert len(G[7])==1044 and len(G[8])==12346
def orders(adj):
    n=len(adj); o=set()
    for X in range(1,1<<n):
        if pc[X]>=3 and pc[X] not in o and all(pc[adj[i]&X]>=2 for i in range(n) if X>>i&1): o.add(pc[X])
    return o
best={}
for n in range(2,9):
    for adj in G[n]:
        o=orders(adj); e=sum(pc[x] for x in adj)//2
        for m in range(1,16):
            F={3+i for i in range(4) if m>>i&1}
            if not (o&F): best[m,n]=max(best.get((m,n),0),e)
for m in range(1,16):
    key="".join(str(3+i) for i in range(4) if m>>i&1)
    vals=list(map(int,open("xf/F%s.txt"%key).read().split()))
    assert all(vals[n-1]==best[m,n] for n in range(2,9)),(key,vals[:8])
print("(a) X_F(2..8) agree with the direct filter for all 15 sets F")
cnt=0
for t in (8,7):
    for adj in G[t]:
        if min(pc[x] for x in adj)<2: continue
        p=C(t)-sum(pc[x] for x in adj)//2
        if p>2*t-7: continue
        I,cov=profile(adj); allp=C(t+1)
        assert I>=set(range(3,t+1))
        for r in range(4,t): assert len(cov[r])==allp
        if p<=t-3: assert len(cov[3])==allp
        cnt+=1
print("(b) growth lemma verified for",cnt,"dense graphs")
