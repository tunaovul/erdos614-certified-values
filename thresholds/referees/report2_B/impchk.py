# `impossible(v,e,F)` must be False whenever a real graph on v vertices with >= e edges avoids all orders in F.
import importlib.util, random, itertools
import os; HERE=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("av",HERE+"/../../verify2.py")
av=importlib.util.module_from_spec(spec); spec.loader.exec_module(av)
def pc(x): return bin(x).count("1")
def orders(adj,v):
    o=set()
    for X in range(1,1<<v):
        n=pc(X)
        if n>=3 and n not in o and all(pc(adj[i]&X)>=2 for i in range(v) if X>>i&1): o.add(n)
    return o
def check(adj,v):
    e=sum(map(pc,adj))//2; o=orders(adj,v)
    F={i for i in range(3,v+3) if i not in o}
    assert not av.impossible(v,e,F),(v,e,adj,o)
    # P must dominate e for every absent order
    for r in F:
        if r>=3: assert e<=av.P(v,r,3),(v,r,e,adj)
cnt=0
for v in range(3,7):
    pairs=list(itertools.combinations(range(v),2))
    for g in range(1<<len(pairs)):
        adj=[0]*v
        for i,(a,b) in enumerate(pairs):
            if g>>i&1: adj[a]|=1<<b; adj[b]|=1<<a
        check(adj,v); cnt+=1
rng=random.Random(5)
for _ in range(30000):
    v=rng.randint(7,11); p=rng.choice([0.15,0.2,0.25,0.3,0.4,0.5,0.7,0.9])
    adj=[0]*v
    for a in range(v):
        for b in range(a+1,v):
            if rng.random()<p: adj[a]|=1<<b; adj[b]|=1<<a
    check(adj,v); cnt+=1
# structured: cycles, thetas, Petersen, K33-subdivisions, Heawood-ish pieces plus trees
def cyc(n): return [(i,(i+1)%n) for i in range(n)]
pet=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
for edges,v in [(pet,10)]+[(cyc(n),n) for n in range(3,12)]:
    adj=[0]*v
    for a,b in edges: adj[a]|=1<<b; adj[b]|=1<<a
    check(adj,v); cnt+=1
    for _ in range(200):  # delete random edges of petersen
        ad=list(adj)
        for a,b in rng.sample(edges,rng.randint(0,3)): ad[a]&=~(1<<b); ad[b]&=~(1<<a)
        check(ad,v); cnt+=1
print("impossible/P never contradicted on",cnt,"real graphs")
