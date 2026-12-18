# Referee: rebuild stage-7 constructions from the table in q7_1.md, attach to K_{k+1}, check cores of order k+2.
import sys, itertools, subprocess, os, math
from math import comb
E=[(0,1),(0,2),(0,3),(1,4),(1,5),(2,6),(2,7),(3,8),(3,9),(4,6),(4,8),(5,7),(5,9),(6,10),(7,11),(8,11),(9,10),(10,11)]
w=[2]+[1]*16+[2]
ROWS={0:(12,"bridge",None,"4 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 4"),
      1:(13,"bridge",None,"2 3 2 3 3 3 3 3 3 2 3 2 3 1 1 1 1 6"),
      2:(20,"ident",5,"6 3 4 3 4 5 3 4 3 4 3 4 3 3 3 3 3 7"),
      3:(9,"bridge",None,"3 1 2 1 2 2 1 2 1 2 1 2 2 2 1 2 1 3"),
      4:(16,"ident",0,"5 2 4 4 2 2 4 2 4 4 2 4 2 2 2 2 2 6"),
      5:(11,"bridge",None,"2 3 2 2 2 2 2 2 2 2 3 2 3 1 1 1 1 5")}
def H7(k): return (10*k+2)//3-6+(k%2)
def lengths(k):
    k0,mode,e,s=ROWS[k%6]; x=[int(t) for t in s.split()]
    assert k>=k0 and (k-k0)%6==0
    a=(k-k0)//6
    return mode,e,[xi+a*wi for xi,wi in zip(x,w)]
def subdivision(x):
    """vertices 0..11 branch; returns adjacency dict and list of paths (vertex lists)"""
    adj={i:set() for i in range(12)}; nxt=12; paths=[]
    for (a,b),l in zip(E,x):
        assert l>=1
        p=[a]+list(range(nxt,nxt+l-1))+[b]; nxt+=l-1
        for u,v in zip(p,p[1:]):
            adj.setdefault(u,set()); adj.setdefault(v,set())
            assert v not in adj[u]      # simple
            adj[u].add(v); adj[v].add(u)
        paths.append(p)
    return adj,paths
def whole(k,x,mode,e,where):
    """K_{k+1} on labels ('c',i); subdivision vertices ('s',v). bridge: clique vertex 0 -- subdivision vertex `where`.
    ident: internal vertex number `where` (1-based index along path e) identified with clique vertex 0."""
    adj,paths=subdivision(x)
    name={v:('s',v) for v in adj}
    if mode=="ident":
        z=paths[e][where]; assert len(adj[z])==2 and 0<where<len(paths[e])-1
        name[z]=('c',0)
    G={}
    def add(u,v):
        assert u!=v
        G.setdefault(u,set()); G.setdefault(v,set()); assert v not in G[u]; G[u].add(v); G[v].add(u)
    for i in range(k+1):
        for j in range(i+1,k+1): add(('c',i),('c',j))
    for u in adj:
        for v in adj[u]:
            if u<v: add(name[u],name[v])
    if mode=="bridge": add(('c',0),('s',where))
    n=len(G); ne=sum(len(s) for s in G.values())//2
    N=n-(k+1)
    assert ne==comb(k+1,2)+N+7, (ne,N)
    return G,N
def core_counts(G,k,maxorder):
    """exact number of cores (vertex sets inducing min degree >= 2) of each order <= maxorder.
    Uses only: (i) a vertex of degree 2 in G that lies in a core forces both neighbours; (ii) clique vertices
    ('c',i), i>=1 have identical neighbourhoods up to themselves (interchangeable)."""
    c0=('c',0); others=[('c',i) for i in range(1,k+1)]
    for v in others: assert G[v]==(set(others)|{c0})-{v}
    A=[v for v in G if v[0]=='s']
    special=[v for v in A if len(G[v])!=2]
    if any(u[0]=='s' for u in G[c0]): special_all=special+[c0]
    else: special_all=special
    sp=set(special_all)
    # segments: maximal paths through degree-2 's' vertices between specials
    segs=[]; seen=set()
    for s in special_all:
        for nb in G[s]:
            if nb[0]=='c' and s[0]=='c': continue
            if nb in sp:
                if (nb,s) not in seen and (s,nb) not in seen: seen.add((s,nb)); segs.append((s,nb,0))
                continue
            if nb in seen: continue
            prev=s; cur=nb; inter=[cur]
            while cur not in sp:
                nx=[t for t in G[cur] if t!=prev]; assert len(nx)==1
                prev,cur=cur,nx[0]
                if cur not in sp: inter.append(cur)
            for t in inter: seen.add(t)
            segs.append((s,cur,len(inter)))
    assert sum(sg[2] for sg in segs)+len(special)==len(A)
    short=[(a,b) for a,b,l in segs if l==0]; long_=[(a,b,l) for a,b,l in segs if l>0]
    assert all(a!=b for a,b in short)
    counts=[0]*(maxorder+1)
    Aspecial=[v for v in special_all]            # c0 included here if it touches the subdivision
    c0_in_A = c0 in sp
    nS=len(Aspecial); idx={v:i for i,v in enumerate(Aspecial)}
    for mask in range(1<<nS):
        B=[Aspecial[i] for i in range(nS) if mask>>i&1]; Bs=set(B)
        base=len(B)
        if base>maxorder: continue
        deg0={v:0 for v in B}
        for a,b in short:
            if a in Bs and b in Bs: deg0[a]+=1; deg0[b]+=1
        avail=[(a,b,l) for a,b,l in long_ if a in Bs and b in Bs]
        rem=[dict() for _ in range(len(avail)+1)]
        for v in B: rem[len(avail)][v]=0
        for i in range(len(avail)-1,-1,-1):
            rem[i]=dict(rem[i+1]); a,b,l=avail[i]; rem[i][a]+=1; rem[i][b]+=1
        def rec(i,size,deg):
            if size>maxorder: return
            ri=rem[i]
            for v in B:
                if v!=c0 and deg[v]+ri[v]<2: return
            if i==len(avail):
                # clique side
                for c0in in ((True,) if (c0_in_A and c0 in Bs) else ((False,) if c0_in_A else (False,True))):
                    for j in range(0,k+1):
                        order=size+j+(1 if (c0in and not c0_in_A) else 0)
                        if order>maxorder or order==0: continue
                        ok=True
                        if j>=1 and j-1+(1 if c0in else 0)<2: ok=False
                        for v in B:
                            d=deg[v]
                            if v==c0: d+=j
                            if d<2: ok=False;break
                        if ok and c0in and not c0_in_A and j<2: ok=False
                        if ok: counts[order]+=comb(k,j)
                return
            a,b,l=avail[i]
            rec(i+1,size,deg)
            deg[a]+=1; deg[b]+=1
            rec(i+1,size+l,deg)
            deg[a]-=1; deg[b]-=1
        rec(0,base,deg0)
    return counts
def write(G,m,fn):
    lab={v:i for i,v in enumerate(sorted(G))}
    ed=[(lab[u],lab[v]) for u in G for v in G[u] if lab[u]<lab[v]]
    open(fn,"w").write(f"{len(G)} {len(ed)} {m}\n"+"\n".join(f"{a} {b}" for a,b in ed)+"\n")
def brute(G,m,tag):
    fn=f"g_{tag}.txt"; write(G,m,fn)
    out=subprocess.run(["./brute",fn],capture_output=True,text=True).stdout.strip()
    return int(out.split("cores=")[1]),out
