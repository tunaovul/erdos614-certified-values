# Soundness of the test9 rule set (section 7.1) on real 9-core-free graphs: the true (l,b) must pass every rule.
import sys, random, glob, re, itertools
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../..'); sys.path.insert(0,HERE)
import verify3 as V
from verify3 import C,local,P,impossible
sys.argv=[sys.argv[0]]+sys.argv[1:]
pc=[bin(i).count('1') for i in range(1<<16)]
def pop(x): return pc[x&0xffff]+pc[x>>16]
def rules(u,t,s,sig,l,b,delta):
    I,no3,ind,cover=sig; w=u-l
    if b>local(u,9,s-t): return 'local'
    if any(b>P(u,9-i) for i in I if 9-i>=3): return 'P'
    if impossible(u,b,{9-i for i in I}|{9}): return 'impossible'
    if no3 and ((delta-1+ind)*l>u or b>C(w)+w+(0 if ind else l//2)): return 'no3'
    if ind and b<(delta-1)*l: return 'ind'
    cap=0 if ind else C(l)
    for i in cover:
        short=(8-i)**2//4 if 6 in I else C(8-i)
        cap=min(cap,max(l//2,short))
    if b>cap+C(u)-C(l): return 'cap'
    if (4 in I or 5 in I) and b>cap+l+3*C(w): return 'K23'
    return None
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
st={'graphs':0,'checks':0,'viol':0,'tS':{}}
def check(adj,tag):
    n=len(adj)
    if n<10: return
    best=[];hm=-1
    for size in range(3,10):
        for verts in itertools.combinations(range(n),size):
            X=0
            for v in verts: X|=1<<v
            if all(pop(adj[v]&X)>=2 for v in verts):
                if size==9: return
                h=sum(pop(adj[v]&X) for v in verts)//2-size
                if h>hm: hm=h;best=[]
                if h==hm: best.append((size,verts,X))
    if not best: return
    tm=max(x[0] for x in best)
    st['graphs']+=1
    for t,verts0,X0 in best:
        if t!=tm or t not in (7,8): continue
        adj2,X=strip_leaf_attachments(adj,X0); n2=len(adj2)
        S=[v for v in range(n2) if X>>v&1]; idx={v:i for i,v in enumerate(S)}
        sadj=[sum(1<<idx[w] for w in S if adj2[v]>>w&1) for v in S]
        s=hm+t; u=n2-t
        T=[v for v in range(n2) if not X>>v&1 and adj2[v]&X]
        assert all(pop(adj2[v]&X)==1 for v in T)
        l=len(T); b=sum(pop(a) for a in adj2)//2-s-l
        mind=min([pop(adj2[v]) for v in T],default=9)
        sig=V.signature(sadj)
        for delta in ([2,3] if mind>=3 else [2]):
            st['checks']+=1; st['tS'][t]=st['tS'].get(t,0)+1
            r=rules(u,t,s,sig,l,b,delta)
            if r: st['viol']+=1; print('VIOL',r,tag,(n2,t,s,l,b,delta),sig,adj2)
def from_edges(n,E):
    adj=[0]*n
    for a,b in E: adj[a]|=1<<b; adj[b]|=1<<a
    return adj
def kill(adj):
    n=len(adj)
    while True:
        bad=None
        for verts in itertools.combinations(range(n),9):
            X=0
            for v in verts: X|=1<<v
            if all(pop(adj[v]&X)>=2 for v in verts): bad=verts;break
        if bad is None: return adj
        ed=[(a,b) for a in bad for b in bad if a<b and adj[a]>>b&1]
        a,b=random.choice(ed); adj[a]^=1<<b; adj[b]^=1<<a
random.seed(int(sys.argv[1]))
for f in sorted(glob.glob(HERE+'/../../../exact/certs/H_n*_m9_e*.txt')):
    n,m,e=map(int,re.findall(r'_n(\d+)_m(\d+)_e(\d+)',f)[0])
    if n>17: continue
    E=[tuple(map(int,x.split('-'))) for x in re.findall(r'\d+-\d+',open(f).read())]
    check(from_edges(n,E),f[-18:])
    for rep in range(8):
        a2=from_edges(n,[x for x in E if random.random()>0.05*rep])
        for _ in range(rep): 
            a,b=random.sample(range(n),2); a2[a]|=1<<b; a2[b]|=1<<a
        check(kill(a2),f[-18:]+'~%d'%rep)
print('certs',st,flush=True)
for it in range(int(sys.argv[2])):
    n=random.randint(11,15); adj=[0]*n
    def add(a,b):
        if a!=b: adj[a]|=1<<b; adj[b]|=1<<a
    c=random.choice([7,8,8])
    p=random.choice([1,.9,.7,.5,.4])
    for a in range(c):
        add(a,(a+1)%c)
        for b in range(a):
            if random.random()<p: add(a,b)
    for i in range(c,n): add(i,random.randrange(i)); 
    for _ in range(random.randint(n-c,3*(n-c))): add(random.randrange(n),random.randrange(c-1,n))
    check(kill(adj),'rand%d'%it)
print('FINAL',st)
