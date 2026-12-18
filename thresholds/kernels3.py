"""Integer checks for the weighted kernels of REPORT3.md. Run with python3 -B thresholds/kernels3.py."""
from itertools import combinations
from collections import Counter
from itertools import permutations
if not __debug__: raise RuntimeError('enable assertions')

def cubic(n):
    a=[set() for _ in range(n)]
    def rec(i):
        if i==n:
            yield tuple((v,w) for v in range(n) for w in sorted(a[v]) if v<w)
            return
        classes={}
        for j in range(i+1,n):
            if len(a[j])<3 and not a[i]&a[j]:
                classes.setdefault(tuple(sorted(a[j])),[]).append(j)
        for nbr in combinations([v for group in classes.values() for v in group],3-len(a[i])):
            if any(tuple(v for v in g if v in nbr)!=tuple(g[:len(set(g)&set(nbr))]) for g in classes.values()):continue
            for v in nbr:a[i].add(v);a[v].add(i)
            yield from rec(i+1)
            for v in nbr:a[i].remove(v);a[v].remove(i)
    yield from rec(0)

def cycles(edges):
    adj={}
    for i,(v,w) in enumerate(edges):
        adj.setdefault(v,[]).append((w,i))
        adj.setdefault(w,[]).append((v,i))
    def extend(u,v,used,path):
        for w,i in adj[v]:
            if w==u:
                if len(path)>=2 and i>path[0]:
                    yield tuple(sorted(path+[i]))
            elif w>u and w not in used:
                yield from extend(u,w,used|{w},path+[i])
    return sorted(c for v in adj for c in extend(v,v,{v},[]))


def findcert(edges,cs):
    opts=[c for c in cs if len(c)<=10]
    def dfs(start,n,cap,chosen):
        if n==0:return chosen
        if sum(cap)<4*n:return
        for j in range(start,len(opts)):
            c=opts[j]
            if len(c)>sum(cap)-4*n+4 or any(cap[i]==0 for i in c):continue
            t=cap.copy()
            for i in c:t[i]-=1
            x=dfs(j+1,n-1,t,chosen+[c])
            if x:return x
    opts.sort(key=len)
    return dfs(0,6,[2]*len(edges),[])
W=[(i,(i+1)%8) for i in range(8)]+[(i,i+4) for i in range(4)]
P=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(i+5,5+(i+2)%5) for i in range(5)]

def is_wagner(e):
    return any({tuple(sorted((a[i],a[j]))) for i,j in W}==set(e)
               for a in permutations(range(8)))

for n in (8,10):
    stats=Counter()
    for e in cubic(n):
        assert all(sum(i in p for p in e)==3 for i in range(n))
        cs=cycles(e)
        assert min(map(len,cs))>=4
        cert=findcert(e,cs)
        if cert:
            assert len(cert)==6 and all(c in cs for c in cert)
            assert max(Counter(i for c in cert for i in c).values())<=2
            stats["six cycles"]+=1
        else:
            assert n==8 and is_wagner(e)
            stats["Wagner"]+=1
    print("Cubic leaves",n,stats)

def check(e,k,w,z=-1,step=None,period=None,extra=0):
    assert min(w)>=1
    assert sum(w)==((8*k+2)//3+(k%6 in (1,3)) if e==W else 3*k)+(z>=0)+extra
    if z>=0:assert w[z]>=2
    cs=cycles(e)
    assert len(cs)==(29 if e==W else 57)
    for c in cs:
        h=sum(w[i] for i in c)-k
        assert h>=(z in c) and h!=2,(k,c,h)
        if step:
            delta=sum(step[i] for i in c)-period
            assert delta>=0 and (delta==0 or h+delta>2)
    print("construction",len(e),k,sum(w),z,"cycles",len(cs))

base5={
    7:([1,2,1,2,2,1,2,1,1,3,1,3],-1),
    8:([2,2,1,1,2,2,1,1,2,2,2,5],11),
    9:([2,2,1,2,2,2,2,1,2,3,2,4],-1),
    10:([2,2,1,3,2,2,2,1,3,3,3,4],3),
    11:([2]*8+[3,4,3,4],-1),
    12:([2]*8+[4]*4,-1),
    14:([3,3,1,3,3,3,3,2,4,4,4,6],7)
}
for k,(w,z) in base5.items():
    check(W,k,w,z,None if k==8 else [1]*8+[2]*4,6)

triples=[(0,8,12),(1,9,13),(2,5,14),(3,6,10),(4,7,11)]
for k in [9,11,12,13]+list(range(15,28)):
    a={9:[1,2,2,2,2],12:[2,2,2,2,4],16:[2,2,4,4,4],18:[3,3,3,3,6]}.get(
        k,[(k+j)//5 for j in range(5)])
    w=[0]*15
    for v,h in zip(a,triples):
        for i in h:w[i]=v
    z=-1
    if k==22:
        z=0
        w[z]+=1
    check(P,k,w,z,[1]*15 if k>=23 else None,5)

for k in range(7,19):
    assert (8*k+2)//3-4+(k%6 in (1,3))>=(9*k+3)//4-3+(k%4==3)+2
    assert (11*k+3)//4>=(8*k+2)//3+(k%6 in (1,3))
for D,c,r,s in [(41,82,3,4),(20,40,51,100)]:
    assert 4000*(D+1)**2*r**(D-1)<c*s**(D-1)
    assert (D+2)**2*r<(D+1)**2*s
check(P,10,[1,1,3,3,3,3,3,3,1,1,3,3,1,1,2],extra=2)
check(P,14,[1,3,3,3,5,3,3,5,1,3,3,4,1,3,3],4,extra=1)

def explicit(k,edges,w,path,N,saving,extra=False):
    # Subdivide first. Then identify an internal vertex with one clique vertex.
    n=1+max(max(edge) for edge in edges)
    E=[]
    z=None
    for i,((u,v),length) in enumerate(zip(edges,w)):
        if path==i:
            assert length>=2
            z=n
        seq=[u]+list(range(n,n+length-1))+[v]
        E.extend(zip(seq,seq[1:]))
        n+=length-1
    if extra:
        assert n==15 and z==12
        E.extend([(0,15),(15,16),(16,13)])
        n+=2
    assert z is not None and n==N+1
    E.extend(combinations([z]+list(range(n,n+k)),2))
    n+=k
    A=[0]*n
    for i,j in E:
        assert i!=j and not (A[i]>>j)&1
        A[i]|=1<<j
        A[j]|=1<<i
    assert len(E)==k*(k+1)//2+N+saving
    cnt=0
    for sub in combinations(range(n),k+2):
        X=sum(1<<i for i in sub)
        assert any(not (A[i]&X) or not ((A[i]&X)&((A[i]&X)-1)) for i in sub),sub
        cnt+=1
    print("explicit",k,N,saving,n,len(E),cnt)
explicit(6,W,[2,2,1,1,2,2,1,1,1,1,1,4],11,14,5)
explicit(6,W,[2,2,1,1,2,2,1,1,1,1,1,4],11,16,6,extra=True)
print("Kernel checks passed.")
