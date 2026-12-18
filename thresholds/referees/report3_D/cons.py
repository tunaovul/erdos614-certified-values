# Independent construction check for REPORT3 section 2 (referee D). No code shared with kernels3.py.
import itertools, sys, math
def C(v): return v*(v-1)//2
def H4(k): return -(-9*k//4)-3+(1 if k%4==3 else 0)
def H5(k): return -(-8*k//3)-4+(1 if k%6 in (1,3) else 0)
def H6(k): return 3*k-5
WAG=[(i,(i+1)%8) for i in range(8)]+[(i,i+4) for i in range(4)]
PET=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+((i+2)%5)) for i in range(5)]
K34=[(i,3+j) for i in range(3) for j in range(4)]
ROWS={7:("12122121","1313",None),8:("22112211","2225",11),9:("22122221","2324",None),10:("22132221","3334",3),
      11:("22222222","3434",None),12:("22222222","4444",None),14:("33133332","4446",7)}
def wagner(k):
    if k==8: k0,a=8,0
    else:
        k0={1:7,3:9,4:10,5:11,0:12,2:14}[k%6]; a=(k-k0)//6
        if a<0: return None
    rim,ch,idp=ROWS[k0]
    L=[int(c)+a for c in rim]+[int(c)+2*a for c in ch]
    return L,idp
TRIP=[(0,8,12),(1,9,13),(2,5,14),(3,6,10),(4,7,11)]
def petersen(k):
    a=[(k+i)//5 for i in range(5)]
    exc={9:[1,2,2,2,2],12:[2,2,2,2,4],16:[2,2,4,4,4],18:[3,3,3,3,6]}
    if k in exc: a=exc[k]
    L=[0]*15
    for i,t in enumerate(TRIP):
        for e in t: L[e]=a[i]
    idp=None
    if k==22: L[0]+=1; idp=0
    return L,idp
def cycles(nv,E):
    """all simple cycles of a multigraph-free kernel as frozensets of edge indices"""
    adj={v:[] for v in range(nv)}
    for i,(a,b) in enumerate(E): adj[a].append((b,i)); adj[b].append((a,i))
    out=set()
    def dfs(start,v,used,vis):
        for (w,i) in adj[v]:
            if i in used: continue
            if w==start and len(used)>=2: out.add(frozenset(used|{i})); continue
            if w in vis or w<start: continue
            dfs(start,w,used|{i},vis|{w})
    for s in range(nv): dfs(s,s,frozenset(),{s})
    return out
def subdiv(nv,E,L):
    """returns n, edge list, and internal vertex lists per kernel edge"""
    n=nv; edges=[]; internal=[]
    for (a,b),l in zip(E,L):
        assert l>=1
        ins=list(range(n,n+l-1)); n+=l-1
        chain=[a]+ins+[b]
        edges+=list(zip(chain,chain[1:])); internal.append(ins)
    assert len(set(map(frozenset,edges)))==len(edges)
    return n,edges,internal
def core_orders(nv,E,L):
    """orders of all cores of the subdivision: unions of whole paths, induced, min degree>=2"""
    res={}
    m=len(E)
    for mask in range(1,1<<m):
        deg=[0]*nv
        for i in range(m):
            if mask>>i&1:
                a,b=E[i]; deg[a]+=1; deg[b]+=1
        if any(d==1 for d in deg): continue
        ok=True
        for i in range(m):
            if not mask>>i&1 and L[i]==1 and deg[E[i][0]] and deg[E[i][1]]: ok=False;break
        if not ok: continue
        order=sum(1 for d in deg if d)+sum(L[i]-1 for i in range(m) if mask>>i&1)
        rank=bin(mask).count("1")-sum(1 for d in deg if d)  # e-v ; (components unknown) 
        res.setdefault(order,0); res[order]+=1
    return res
def check(name,nv,E,L,idp,k,j,Hclaim):
    W=sum(L); v=W-j+1
    cyc=cycles(nv,E)
    lens=sorted(sum(L[i] for i in c) for c in cyc)
    girth=lens[0]
    ok=girth>=k and (k+2) not in lens
    if idp is None: ok=ok and v==Hclaim
    else:
        ok=ok and v==Hclaim+1 and L[idp]>=2 and min(sum(L[i] for i in c) for c in cyc if idp in c)>=k+1
    co=core_orders(nv,E,L)
    ok=ok and (k+2) not in co and min(co)>=k
    # rank>=2 cores: everything that is not a single cycle
    nonc=sorted(set(co)-set(lens))
    newv=Hclaim; newe=W+(1 if idp is None else 0)
    saving=newe-newv
    ok=ok and saving==j
    return ok,dict(W=W,v=v,girth=girth,ncyc=len(cyc),lens=sorted(set(lens))[:6],minrank2=min([o for o in co if o not in lens] or [None]),saving=saving)
def dump(fn,nv,E,L,idp,k,zpos=0,bridge_at=0):
    """write whole graph K_{k+1} + subdivision (bridge or identification) for the C checker"""
    n,edges,internal=subdiv(nv,E,L)
    cl=list(range(n,n+k+1))
    edges=list(edges)
    if idp is None:
        edges+= [(bridge_at,cl[0])]
        edges+=[(a,b) for a,b in itertools.combinations(cl,2)]
        tot=n+k+1
    else:
        z=internal[idp][zpos]
        cl=[z]+cl[:k]
        edges+=[(a,b) for a,b in itertools.combinations(cl,2)]
        tot=n+k
    with open(fn,"w") as f:
        f.write(f"{tot} {len(edges)} {k+2}\n")
        for a,b in edges: f.write(f"{a} {b}\n")
    return tot,len(edges),n,internal
if __name__=="__main__":
    KM=int(sys.argv[1]) if len(sys.argv)>1 else 30
    assert len(cycles(8,WAG))==29 and len(cycles(10,PET))==57
    bad=[]
    for k in range(7,KM+1):
        L,idp=wagner(k)
        ok,info=check("W",8,WAG,L,idp,k,5,H5(k))
        if k<=30 or not ok: print("rank5 k=%d H5=%d id=%s ok=%s %s"%(k,H5(k),idp,ok,info))
        if not ok: bad.append(("W",k))
    for k in range(7,KM+1):
        L,idp=petersen(k)
        if min(L)<1: print("rank6 k=%d: default lengths not positive"%k); continue
        ok,info=check("P",10,PET,L,idp,k,6,H6(k))
        claimed = k in (9,11,12,13) or k>=15
        if k<=30 or ok!=claimed: print("rank6 k=%d H6=%d id=%s ok=%s claimed=%s %s"%(k,H6(k),idp,ok,claimed,info))
        if ok!=claimed: bad.append(("P",k,ok,claimed))
    # K_{3,4}
    print("K34 k=8",check("K",7,K34,[2]*12,None,8,6,H6(8)))
    print("K34 k=7 (bound 18, identify)",check("K",7,K34,[2]*12,0,7,6,18))
    print("Pet k=10 (bound 27)",check("P",10,PET,[1,1,3,3,3,3,3,3,1,1,3,3,1,1,2],None,10,6,27))
    print("Pet k=14 (bound 38)",check("P",10,PET,[1,3,3,3,5,3,3,5,1,3,3,4,1,3,3],4,14,6,38))
    print("BAD:",bad)
