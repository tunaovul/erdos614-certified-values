# Soundness fuzz for the verifier's `test` rules (q3 mode, no min-degree input):
# build real m-core-free graphs H, take real closed cores S, and check that the rules never
# "reject" the true (m,N,d,s) with E := e(H).  Any rejection would expose an unsound bound.
import sys, random, importlib.util, itertools
import os; HERE=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("av",HERE+"/../../verify2.py")
av=importlib.util.module_from_spec(spec); spec.loader.exec_module(av)
C=av.C; P=av.P; gir=av.gir; impossible=av.impossible
def rejected(m,N,d,s,E,delta=False):
    lo=hi=s
    t=m-d; u=N+d-1; R=m if d<=2 else t+1
    if d>=4 and E-hi>gir(u+1,d+1): return "contract"
    b=E-hi-u; h=(t-1)//2
    if d>=2 or lo>C(t-h)+2*h:
        L=u
        while L and C(u)-C(L)+L<E-hi: L-=1
        b=E-hi-L
        if delta: b=max(b,(6*u+4)//5)
    if b>C(u): return "b>C(u)"
    small={i for i in range(3,t) if lo>P(t,i,3)}|{0,t}
    big={i for i in range(3,m) if b>P(u,i,3)}|{0}
    fu={j-i for j in range(R,m+1) for i in small if j-i>=3}
    if big&fu: return "big&fu"
    if impossible(u,b,fu): return "impU"
    fs={j-i for j in range(R,m+1) for i in big if j-i>=3}
    if impossible(t,lo,fs): return "impS"
    return None
def pc(x): return bin(x).count("1")
def is_core(adj,X):
    r=X
    while r:
        v=(r&-r).bit_length()-1; r&=r-1
        if pc(adj[v]&X)<2: return False
    return X!=0
def has_core_order(adj,n,m,must=0):
    # any core of order m (optionally containing both bits of `must`)
    for comb in itertools.combinations(range(n),m):
        X=0
        for v in comb: X|=1<<v
        if must and (X&must)!=must: continue
        if is_core(adj,X): return True
    return False
def rand_graph(n,m,rng,seedclique):
    adj=[0]*n
    edges=[(i,j) for i in range(n) for j in range(i+1,n)]
    rng.shuffle(edges)
    if seedclique:
        k=rng.choice([m-1,m-2,m-3])
        pre=[(i,j) for i in range(k) for j in range(i+1,k)]
        edges=pre+[e for e in edges if e not in pre]
    for (i,j) in edges:
        adj[i]|=1<<j; adj[j]|=1<<i
        if has_core_order(adj,n,m,(1<<i)|(1<<j)):
            adj[i]^=1<<j; adj[j]^=1<<i
    return adj
rng=random.Random(int(sys.argv[1]))
trials=int(sys.argv[2]); checks=0; stats={}
for _ in range(trials):
    m=rng.choice([6,7,8]); n=rng.randint(m+1,13 if m<8 else 12); N=n-m+1
    adj=rand_graph(n,m,rng,rng.random()<0.7)
    E=sum(pc(a) for a in adj)//2
    mind=min(pc(a) for a in adj)
    assert not has_core_order(adj,n,m)
    # all cores below m
    cores={}
    for X in range(1,1<<n):
        if 3<=pc(X)<m and is_core(adj,X): cores.setdefault(pc(X),[]).append(X)
    if not cores: continue
    tmax=max(cores)
    for t,lst in cores.items():
        d=m-t
        if d>2 and t!=tmax: continue
        for X in lst:
            closed=all(pc(adj[v]&X)<=1 for v in range(n) if not X>>v&1)
            if not closed:
                assert d==2 or True
                continue
            s=sum(pc(adj[v]&X) for v in range(n) if X>>v&1)//2
            r=rejected(m,N,d,s,E)
            checks+=1
            assert r is None,("UNSOUND",m,N,d,s,E,r,adj)
            if mind>=3:
                r=rejected(m,N,d,s,E,True); assert r is None,("UNSOUND delta",m,N,d,s,E,r,adj)
            stats[(m,d)]=stats.get((m,d),0)+1
print("fuzz ok; closed cores checked:",checks,sorted(stats.items()))
