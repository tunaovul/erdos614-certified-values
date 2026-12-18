# End-to-end soundness fuzz: real m-core-free graphs must never be rejected by Astra's rules.
# run from the folder that contains the referee files
import sys, random, glob, re, itertools
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../..')
import verify3 as V
from verify3 import C
pc=[bin(i).count('1') for i in range(1<<16)]
def pop(x): return pc[x&0xffff]+pc[x>>16]
def edges_of(adj): return sum(pop(a) for a in adj)//2
def is_core(adj,X,verts):
    for v in verts:
        if pop(adj[v]&X)<2: return False
    return True
def cores(adj,maxsize):
    n=len(adj); out=[]
    for size in range(3,maxsize+1):
        for verts in itertools.combinations(range(n),size):
            X=0
            for v in verts: X|=1<<v
            if is_core(adj,X,verts): out.append((size,X,verts))
    return out
def eX(adj,verts,X): return sum(pop(adj[v]&X) for v in verts)//2
def prune(adj):
    n=len(adj); alive=(1<<n)-1; ch=True
    while ch:
        ch=False
        for v in range(n):
            if alive>>v&1 and pop(adj[v]&alive)<=1: alive&=~(1<<v); ch=True
    vs=[v for v in range(n) if alive>>v&1]; idx={v:i for i,v in enumerate(vs)}
    return [sum(1<<idx[w] for w in vs if adj[v]>>w&1) for v in vs]

def strip_leaf_attachments(adj,X):
    # delete vertices outside X with degree<=1 that have a neighbour in X (repeat); relabel. Cores are unchanged.
    n=len(adj); alive=(1<<n)-1; ch=True
    while ch:
        ch=False
        for v in range(n):
            if alive>>v&1 and not X>>v&1 and adj[v]&X and pop(adj[v]&alive)<=1: alive&=~(1<<v); ch=True
    vs=[v for v in range(n) if alive>>v&1]; idx={v:i for i,v in enumerate(vs)}
    nadj=[sum(1<<idx[w] for w in vs if adj[v]>>w&1) for v in vs]
    nX=sum(1<<idx[v] for v in vs if X>>v&1)
    return nadj,nX
def girth(adj):
    n=len(adj); best=10**9
    for s in range(n):
        dist={s:0}; par={s:-1}; q=[s]
        for x in q:
            for y in range(n):
                if adj[x]>>y&1:
                    if y not in dist: dist[y]=dist[x]+1; par[y]=x; q.append(y)
                    elif par[x]!=y: best=min(best,dist[x]+dist[y]+1)
    return best
stats={'graphs':0,'screens':0,'imp':0,'viol':0}
def check(adj,m,tag):
    n=len(adj)
    if n<m: return
    cs=cores(adj,m)
    if any(sz==m for sz,_,_ in cs): return
    e=edges_of(adj); N=n-m+1
    stats['graphs']+=1
    orders={sz for sz,_,_ in cs}
    for size in range(m+1,n+1):
        for verts in itertools.combinations(range(n),size):
            X=0
            for v in verts: X|=1<<v
            if is_core(adj,X,verts): orders.add(size);break
    # girth / impossible / P checks on whole graph
    g=girth(adj)
    if g<10**9: assert V.gir(n,g)>=e,('gir',tag,n,g,e)
    else: assert e<=n-1
    missing=[i for i in range(3,n+1) if i not in orders]
    exc=[(eX(adj,vs,X)-sz,sz,X,vs) for sz,X,vs in cs]
    if not exc: return
    hmax=max(x[0] for x in exc)
    for _ in range(6):
        F=set(random.sample(missing,random.randint(0,len(missing)))) if _ else set(missing)
        stats['imp']+=1
        if V.impossible(n,e,F,hmax,m) or V.impossible(n,e,F): stats['viol']+=1; print('VIOL impossible',tag,n,e,sorted(F),adj)
    for r in missing:
        if r>=3 and e>V.P(n,r): stats['viol']+=1; print('VIOL P',tag,n,r,e,V.P(n,r))
    assert e<=V.local(n,m,hmax)
    tmax=max(x[1] for x in exc if x[0]==hmax)
    for h,t,X0,vs in exc:
        if h!=hmax or t!=tmax: continue
        d=m-t; s=h+t
        if not 1<=d<=m-3: continue
        adj2,X=strip_leaf_attachments(adj,X0)
        n2=len(adj2); N2=n2-m+1; e2=edges_of(adj2)
        if N2<1: continue
        T=[v for v in range(n2) if not X>>v&1 and adj2[v]&X]
        assert all(pop(adj2[v]&X)==1 for v in T)
        mind=min([pop(adj2[v]) for v in T],default=9)
        assert mind>=2
        for delta in ([2,3] if mind>=3 else [2]):
            lam=e2-C(m-1)-N2-(delta==3)
            level=(lam,(lambda k:N2) if delta==3 else (lambda k:-99))
            for lo,hi in [(s,s),(max(t,s-random.randint(0,3)),s),(s,min(C(t),s+random.randint(0,3))),(max(t,s-5),min(C(t),s+5)),(t,C(t))]:
                stats['screens']+=1
                if V.screen(m,N2,d,level,lo,hi) is True:
                    stats['viol']+=1; print('VIOL screen',tag,(m,N2,d,s,lo,hi,delta,e2),adj2)
def from_edges(n,E):
    adj=[0]*n
    for a,b in E: adj[a]|=1<<b; adj[b]|=1<<a
    return adj
def kill(adj,m):
    # remove random edges of m-cores until none
    n=len(adj)
    while True:
        bad=None
        for verts in itertools.combinations(range(n),m):
            X=0
            for v in verts: X|=1<<v
            if is_core(adj,X,verts): bad=verts;break
        if bad is None: return adj
        ed=[(a,b) for a in bad for b in bad if a<b and adj[a]>>b&1]
        a,b=random.choice(ed); adj[a]^=1<<b; adj[b]^=1<<a
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
maxn=int(sys.argv[2]) if len(sys.argv)>2 else 16
# 1. certificates and perturbations
for f in sorted(glob.glob(HERE+'/../../../exact/certs/H_n*_m*_e*.txt')):
    n,m,e=map(int,re.findall(r'_n(\d+)_m(\d+)_e(\d+)',f)[0])
    if n>maxn+2 or m<5: continue
    E=[tuple(map(int,x.split('-'))) for x in re.findall(r'\d+-\d+',open(f).read())]
    assert len(E)==e
    adj=from_edges(n,E); check(adj,m,f[-20:])
    if n>maxn: continue
    for rep in range(6):
        E2=[x for x in E if random.random()>0.08*rep]
        check(from_edges(n,E2),m,f[-20:]+'~%d'%rep)
        # add random edges then kill
        a2=from_edges(n,E2)
        for _ in range(rep+1):
            a,b=random.sample(range(n),2); a2[a]|=1<<b; a2[b]|=1<<a
        check(kill(a2,m),m,f[-20:]+'+%d'%rep)
print('after certs',stats,flush=True)
# 2. random families
for it in range(int(sys.argv[3]) if len(sys.argv)>3 else 400):
    m=random.randint(5,9); n=random.randint(m+1,min(maxn,3*m))
    kind=random.random()
    adj=[0]*n
    def add(a,b):
        if a!=b: adj[a]|=1<<b; adj[b]|=1<<a
    if kind<0.35:
        c=random.randint(m-3,m-1)
        for a in range(c):
            for b in range(a):
                if random.random()<random.choice([1,1,.9,.7]): add(a,b)
        for _ in range(random.randint(n-c,2*(n-c)+3)):
            add(random.randint(max(0,c-2),n-1),random.randint(c,n-1))
    elif kind<0.7:
        p=random.uniform(0.15,0.6)
        for a in range(n):
            for b in range(a):
                if random.random()<p: add(a,b)
    else:
        # two dense blobs plus sparse connections
        c=random.randint(3,m-1); c2=random.randint(3,max(3,min(m-1,n-c)))
        for a in range(c):
            for b in range(a): add(a,b)
        for a in range(c,min(n,c+c2)):
            for b in range(c,a):
                if random.random()<.8: add(a,b)
        for _ in range(random.randint(2,n)):
            add(random.randrange(n),random.randrange(n))
    check(kill(adj,m),m,'rand%d'%it)
    if it%50==0: print(it,stats,flush=True)
print('FINAL',stats)
