# stress `impossible`, `gir`, `bridge` on structured graphs (cycles, cliques + long cycles, subdivisions)
import sys, random, itertools
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../..')
import verify3 as V
pc=[bin(i).count('1') for i in range(1<<17)]
def spectrum(adj):
    n=len(adj); orders=set(); best={}
    for X in range(1,1<<n):
        k=pc[X]
        if k<3: continue
        ok=True; Y=X; e=0
        while Y:
            v=(Y&-Y).bit_length()-1; Y&=Y-1
            c=pc[adj[v]&X]
            if c<2: ok=False;break
            e+=c
        if ok:
            orders.add(k); best[k]=max(best.get(k,0),e//2-k)
    return orders,best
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
random.seed(int(sys.argv[1])); st={'g':0,'calls':0,'viol':0,'tight':0}
for it in range(int(sys.argv[2])):
    n=random.randint(6,15); adj=[0]*n
    def add(a,b):
        if a!=b: adj[a]|=1<<b; adj[b]|=1<<a
    kind=random.randrange(5); pos=0
    if kind==0:   # equal cycles + extras
        c=random.randint(3,6)
        while pos+c<=n:
            for i in range(c): add(pos+i,pos+(i+1)%c)
            pos+=c
            if random.random()<.25: break
    elif kind==1: # clique-ish + cycles
        y=random.randint(3,6)
        for a in range(y):
            for b in range(a):
                if random.random()<.9: add(a,b)
        pos=y
        while pos+3<=n and random.random()<.8:
            c=random.randint(3,min(8,n-pos))
            for i in range(c): add(pos+i,pos+(i+1)%c)
            pos+=c
    elif kind==2: # long cycle with chords
        for i in range(n): add(i,(i+1)%n)
        pos=n
    elif kind==3: # random tree-ish sparse
        for i in range(1,n): add(i,random.randrange(i))
        pos=n
    else:
        y=random.randint(3,5)
        for a in range(y):
            for b in range(a): add(a,b)
        pos=y
    for i in range(pos,n): add(i,random.randrange(max(1,i)))
    for _ in range(random.choice([0,0,1,1,2,3,5])): add(random.randrange(n),random.randrange(n))
    orders,best=spectrum(adj); e=sum(pc[a] for a in adj)//2
    g=girth(adj); st['g']+=1
    if g<10**9:
        if V.gir(n,g)<e: st['viol']+=1; print('VIOL gir',n,g,e,adj)
        if V.gir(n,g)==e: st['tight']+=1
    missing=[i for i in range(3,n+1) if i not in orders]
    for m in range(4,n+2):
        h=max([x for k,x in best.items() if k<=m],default=0)
        for rep in range(3):
            F=set(missing) if rep==0 else set(random.sample(missing,random.randint(0,len(missing))))
            st['calls']+=2
            if V.impossible(n,e,F) or V.impossible(n,e,F,h,m):
                st['viol']+=1; print('VIOL imp',n,e,sorted(F),h,m,adj)
    for r in missing:
        if e>V.P(n,r): st['viol']+=1; print('VIOL P',n,r,e)
print('FINAL',st)
