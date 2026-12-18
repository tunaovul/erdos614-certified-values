import random, itertools
rnd=random.Random(7)
def cores(M,adj):
    out={}  # order -> list of masks
    for s in range(1,1<<M):
        ok=True; x=s
        while x:
            v=(x&-x).bit_length()-1; x&=x-1
            if bin(adj[v]&s).count('1')<2: ok=False;break
        if ok: out.setdefault(bin(s).count('1'),[]).append(s)
    return out
def test(M,edges):
    adj=[0]*M
    for i,j in edges: adj[i]|=1<<j; adj[j]|=1<<i
    full=(1<<M)-1
    if any(bin(a).count('1')<2 for a in adj): return 0
    cs=cores(M,adj); e=len(edges); n=0
    for tau in (1,2):
        for l in range(0,(M-tau)//2+1):
            if any(o in cs for o in range(l+1,M-tau+1)): continue
            n+=1
            Q=0
            for o in cs:
                if o<=l:
                    for s in cs[o]: Q|=s
            q=bin(Q).count('1')
            if q==0:
                if M>=6: assert e==M and all(bin(a).count('1')==2 for a in adj),(M,edges,tau,l)
            else:
                assert 3<=q<=l,(M,edges,tau,l,q)
                if M-q>=5:
                    R=full&~Q
                    eQ=sum(1 for i,j in edges if Q>>i&1 and Q>>j&1)
                    assert e==eQ+M-q+1,(M,edges,tau,l,q)
                    degs=sorted(bin(adj[v]&R).count('1') for v in range(M) if R>>v&1)
                    assert degs==[1,1]+[2]*(M-q-2),(M,edges)
                    for v in range(M):
                        if R>>v&1:
                            assert bin(adj[v]&Q).count('1')==(1 if bin(adj[v]&R).count('1')==1 else 0)
    return n
tot=0;hit=0
for trial in range(6000):
    M=rnd.randint(7,11)
    kind=rnd.random()
    E=set()
    def add(i,j):
        if i!=j: E.add((min(i,j),max(i,j)))
    if kind<0.4:
        q=rnd.randint(3,max(3,M//2)); 
        dens=rnd.random()
        for i in range(q):
            for j in range(i+1,q):
                if rnd.random()<0.5+dens/2: add(i,j)
        for i in range(q,M-1): add(i,i+1)
        add(q,rnd.randrange(q)); add(M-1,rnd.randrange(q))
    elif kind<0.6:
        for i in range(M): add(i,(i+1)%M)
    elif kind<0.8:
        # theta / cycle with pendant structures
        c=rnd.randint(M-2,M)
        for i in range(c): add(i,(i+1)%c)
        for v in range(c,M):
            a,b=rnd.sample(range(v),2); add(v,a); add(v,b)
    else:
        ne=rnd.randint(M,M+4)
        while len(E)<ne: add(rnd.randrange(M),rnd.randrange(M))
    for _ in range(rnd.randint(0,2)):
        i,j=rnd.sample(range(M),2); p=(min(i,j),max(i,j))
        if p in E: E.discard(p)
        else: E.add(p)
    k=test(M,sorted(E)); tot+=1; hit+=k
print("graphs",tot,"hypothesis instances",hit,"no violation")
