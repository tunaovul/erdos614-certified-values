# Test Lemma I, Lemma C (with an arbitrary step cap ell in place of L) and the window argument of Theorem N/E.
import random, itertools, math
from collections import deque
def is_core(adj,S): return len(S)>0 and all(len(adj[v]&S)>=2 for v in S)
def shortest_cycle(nodes,nb,through=None):
    # returns (length, vertex list) of a shortest cycle in simple graph; if through given, shortest cycle through it
    best=None
    srcs=[through] if through is not None else nodes
    for s in srcs:
        d={s:0};par={s:None};q=deque([s])
        while q:
            u=q.popleft()
            for v in nb[u]:
                if v not in d: d[v]=d[u]+1;par[v]=u;q.append(v)
                elif par[u]!=v:
                    # candidate closed walk; extract paths
                    pu=[];x=u
                    while x is not None: pu.append(x);x=par[x]
                    pv=[];x=v
                    while x is not None: pv.append(x);x=par[x]
                    if set(pu)&set(pv)=={s}:
                        L=d[u]+d[v]+1
                        if best is None or L<best[0]: best=(L,pu[::-1]+pv[:-1])
    return best
def step(n,adj,S,ell):
    W=[v for v in range(n) if v not in S]
    if S:
        for w in W:
            if len(adj[w]&S)>=2: return {w},'a'
    nodes=W+['z']; nb={v:set(adj[v])-S for v in W}; nb['z']=set()
    for w in W:
        if adj[w]&S: nb[w].add('z'); nb['z'].add(w)
    c=shortest_cycle(nodes,nb)
    if c is None: return None,'forest'
    g=c[0]
    if g>ell: return None,'girth'
    cz=shortest_cycle(nodes,nb,'z')
    if cz is not None and cz[0]==g: Z=cz[1]
    else: Z=c[1]
    assert len(Z)==g and len(set(Z))==g
    U=set(Z)-{'z'}
    SU=S|U
    assert is_core(adj,SU), "S u U not a core"
    assert 2<=len(U)<=g
    newe=sum(1 for u in U for v in adj[u] if v in SU and (v not in U or u<v))
    assert newe<=len(U)+1, ("edge increment",newe,len(U))
    return U,'b'
def edges(adj,S=None):
    if S is None: S=set(adj)
    return sum(len(adj[v]&S) for v in S)//2
random.seed(5); tests=0; winfail=0
for it in range(40000):
    n=random.randint(5,16); p=random.choice([0.15,0.2,0.3,0.4,0.6]); ell=random.randint(3,8)
    adj={v:set() for v in range(n)}
    for i in range(n):
        for j in range(i+1,n):
            if random.random()<p: adj[i].add(j);adj[j].add(i)
    S=set(); sizes=[0]
    while True:
        U,kind=step(n,adj,S,ell)
        if U is None: break
        assert len(U)<=ell
        S=S|U; sizes.append(len(S)); assert is_core(adj,S)
    # at the end Gamma simple with girth > ell: check by recomputation that no parallel edges
    assert not S or all(len(adj[w]&S)<=1 for w in range(n) if w not in S)
    # window property: for each m with ell<=m<=|S_T| some chain member has order in [m-ell+1,m]
    for m in range(1,len(S)+1):
        hit=any(m-ell+1<=s<=m and s>0 for s in sizes)
        if m>=ell: assert hit
        elif not hit: winfail+=1
    tests+=1
print("chain tests passed:",tests,"; windows with m<ell that the chain misses:",winfail)
# Counterexample to Theorem N as stated when m < L: K_{3,4}, n=7, m=3
n=7; L=math.ceil(2*math.log2(n+2)); e=12
print("K_{3,4}: n=7 e=12, threshold 3n/2+C(2)=",1.5*7+1," L=",L," window [m-L+1,m]=[",3-L+1,",3]; cores of order<=3 = triangles: none (bipartite)")
