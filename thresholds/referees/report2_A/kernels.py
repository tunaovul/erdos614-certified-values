# Independent check of REPORT2 (5): min vertices of a connected min-degree-2 graph of cycle rank b and girth>=g,
# via exhaustive enumeration of kernels (multigraphs, min degree>=3) and integer edge lengths.
import itertools, sys
from math import ceil
def kernels(b):
    out={}
    for n in range(1,2*(b-1)+1):
        e=n+b-1
        types=[(i,j) for i in range(n) for j in range(i,n)]
        def rec(idx,left,deg,cur):
            if left==0:
                if min(deg)>=3: yield tuple(cur)
                return
            if idx==len(types): return
            # degree feasibility: total degree = 2e, all >=3
            i,j=types[idx]
            # vertices < i can no longer gain degree
            if any(deg[k]<3 for k in range(i)): return
            for mult in range(left,-1,-1):
                deg[i]+=mult; deg[j]+=mult
                yield from rec(idx+1,left-mult,deg,cur+[(i,j)]*mult)
                deg[i]-=mult; deg[j]-=mult
        seen=set()
        for E in rec(0,e,[0]*n,[]):
            # connected?
            comp=list(range(n))
            def f(x):
                while comp[x]!=x: x=comp[x]
                return x
            for i,j in E: comp[f(i)]=f(j)
            if len({f(x) for x in range(n)})>1: continue
            canon=min(tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in E)) for p in itertools.permutations(range(n)))
            if canon in seen: continue
            seen.add(canon)
            out[(n,canon)]=canon
    return [(n,list(E)) for (n,E) in out]
def cycles(n,E):
    cyc=set()
    for k,(i,j) in enumerate(E):
        if i==j: cyc.add(frozenset([k]))
    inc=[[] for _ in range(n)]
    for k,(i,j) in enumerate(E):
        if i!=j: inc[i].append((k,j)); inc[j].append((k,i))
    def dfs(start,v,usedv,usede):
        for k,w in inc[v]:
            if k in usede: continue
            if w==start and len(usede)>=1:
                cyc.add(frozenset(usede|{k}))
            elif w>start and w not in usedv:
                dfs(start,w,usedv|{w},usede|{k})
    for s in range(n): dfs(s,s,{s},frozenset())
    return [c for c in cyc]
def minlen(n,E,g,special=None,cap=None,collect=False):
    # special: ('v',z) or ('e',k): cycles through it need g+1 (and edge k length>=2)
    m=len(E); cyc=cycles(n,E)
    need=[]
    for c in cyc:
        r=g
        if special:
            if special[0]=='v' and any(special[1] in E[k] for k in c): r=g+1
            if special[0]=='e' and special[1] in c: r=g+1
        need.append((max(c),c,r))
    by=[[] for _ in range(m)]
    for mx,c,r in need: by[mx].append((c,r))
    best=[cap if cap is not None else 10**9]; sols=[]
    L=[0]*m
    def rec(k,tot):
        if tot+(m-k)>best[0] or (not collect and tot+(m-k)>=best[0]): return
        if k==m:
            if collect and tot==best[0]: sols.append(tuple(L))
            elif tot<best[0]: best[0]=tot; sols.clear(); sols.append(tuple(L))
            return
        lo=2 if (special and special==('e',k)) else 1
        for x in range(lo,g+2):
            L[k]=x
            if all(sum(L[q] for q in c)>=r for c,r in by[k]):
                rec(k+1,tot+x)
        L[k]=0
    rec(0,0)
    return best[0],sols
A={2:lambda g:ceil(3*g/2)-1,3:lambda g:2*g-2,4:lambda g:-(-9*g//4)-3}
K={b:kernels(b) for b in (2,3,4)}
print({b:len(K[b]) for b in K})
gmax=int(sys.argv[1]) if len(sys.argv)>1 else 9
for b in (2,3,4):
    for g in range(3,gmax+1):
        cap=A[b](g)+b-1+3
        mv=min(minlen(n,E,g,cap=cap)[0] for n,E in K[b])-(b-1)
        line='b=%d g=%d A=%d min v(connected)=%d'%(b,g,A[b](g),mv)
        assert mv>=A[b](g)
        if b<=3:
            ms=10**9
            for n,E in K[b]:
                for sp in [('v',z) for z in range(n)]+[('e',k) for k in range(len(E))]:
                    ms=min(ms,minlen(n,E,g,special=sp,cap=cap+1)[0]-(b-1))
            assert ms>=A[b](g)+1
            line+=' designated min=%d (need >=%d)'%(ms,A[b](g)+1)
        print(line,flush=True)
# equality case g=8, b=4, v=15 => total length 18
hits=[]
for n,E in K[4]:
    bst,sols=minlen(n,E,8,cap=18,collect=True)
    if bst==18 and sols:
        hits.append((n,E,sols))
for n,E,sols in hits:
    cyc=cycles(n,E)
    print('g=8 v=15 kernel',n,E,'solutions',len(sols))
    for s in sols:
        four=[sum(s[k] for k in c) for c in cyc if len(c)==4]
        assert all(x==8 for x in four) and len(four)==9
print('equality kernels:',len(hits))
