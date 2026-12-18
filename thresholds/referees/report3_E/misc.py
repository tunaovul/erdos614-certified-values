import sys, itertools
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
import reimpl as R
from reimpl import C,H4,H5,H6,TAB,B
# ---- 8.1 table from exact_1.md (own parser)
print('table cells',len(TAB))
for k in range(2,7):
    m=k+2
    ns=sorted(n for (n,r) in TAB if r==m)
    sav={n-m+1:TAB[n,m]-C(m-1)-(n-m+1) for n in ns}
    firsts=[next((N for N in sorted(sav) if sav[N]>=j),None) for j in (4,5,6)]
    print('k',k,'H',(H4(k),H5(k),H6(k)),'first N with saving>=4,5,6:',firsts,'last N in table',max(sav),'savings tail',[sav[N] for N in sorted(sav)][-4:])
# also restricted to order <=20
for k in (2,3):
    m=k+2; sav={n-m+1:TAB[n,m]-C(m-1)-(n-m+1) for (n,r) in TAB if r==m and n<=20}
    print('k',k,'(n<=20 only)',[next((N for N in sorted(sav) if sav[N]>=j),None) for j in (4,5,6)])
# ---- D_v recursion (7.3), own code with own B
D=[0,0,1,2]
for v in range(4,25):
    opts=[D[v-1]+2,B(v,10)]+[y*y//4+D[v-y]+(v-y)//3 for y in range(4,min(6,v)+1)]
    D.append(max(opts))
print('B(v,10) v=4..24',[B(v,10) for v in range(4,25)])
print('D',D,'D24',D[24])
assert D[24]==49 and B(24,10)+10==38 and B(10,6)==12
# ---- k=6 witnesses, built from the text of 8.1
def wagner_sub(rim,chords):
    edges=[(i,(i+1)%8) for i in range(8)]+[(i,i+4) for i in range(4)]
    lens=list(rim)+list(chords)
    E=[];nxt=8;paths=[]
    for (a,b),L in zip(edges,lens):
        p=[a]+list(range(nxt,nxt+L-1))+[b]; nxt+=L-1
        paths.append(p)
        E+=list(zip(p,p[1:]))
    return nxt,E,paths
n,E,paths=wagner_sub([2,2,1,1,2,2,1,1],[1,1,1,4])
assert paths[-1]==[3,12,13,14,7] and n==15 and len(E)==19
clique=[12]+list(range(15,21))
E1=E+[(a,b) for a,b in itertools.combinations(clique,2)]
def check(nv,E,m):
    adj=[0]*nv
    for a,b in E:
        assert a!=b and not adj[a]>>b&1
        adj[a]|=1<<b; adj[b]|=1<<a
    cnt=0
    for S in itertools.combinations(range(nv),m):
        X=0
        for v in S: X|=1<<v
        cnt+=1
        if all(bin(adj[v]&X).count('1')>=2 for v in S): return ('CORE',S)
    return cnt
r=check(21,E1,8); print('k=6 witness 1: 21 vertices,',len(E1),'edges, 8-subsets checked, none a core:',r, 'saving',len(E1)-C(7)-14)
# second: add path 0,15,16,13 with fresh labels for the six other clique vertices
clique2=[12]+list(range(17,23))
E2=E+[(0,15),(15,16),(16,13)]+[(a,b) for a,b in itertools.combinations(clique2,2)]
r=check(23,E2,8); print('k=6 witness 2: 23 vertices,',len(E2),'edges:',r,'saving',len(E2)-C(7)-16)
# ---- 8.2 weaker Q6 constructions: cycle spectra
def cycles_len(nv,E):
    adj={i:[] for i in range(nv)}
    for i,(a,b) in enumerate(E): adj[a].append((b,i)); adj[b].append((a,i))
    out=[]
    def dfs(s,v,vis,used):
        for w,i in adj[v]:
            if w==s and len(used)>=2 and i not in used and used[0]<i: out.append(tuple(used+[i]))
            elif w>s and w not in vis: dfs(s,w,vis|{w},used+[i])
    for s in range(nv): dfs(s,s,{s},[])
    return out
def spectrum(base_edges,nv,lens):
    cyc=cycles_len(nv,base_edges)
    return sorted(set(sum(lens[i] for i in c) for c in cyc)),cyc
pet=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
for k,lens,ident in [(10,(1,1,3,3,3,3,3,3,1,1,3,3,1,1,2),None),(14,(1,3,3,3,5,3,3,5,1,3,3,4,1,3,3),4)]:
    sp,cyc=spectrum(pet,10,lens); W=sum(lens)
    assert len(cyc)==57
    thr=[sum(lens[i] for i in c) for c in cyc if ident in c] if ident is not None else []
    newv=W-5-(1 if ident is not None else 0); newe=W+(0 if ident is not None else 1)
    print('k',k,'Petersen W',W,'cycle lengths',sp,'girth>=k',sp[0]>=k,'no k+2',k+2 not in sp,
          'min through ident edge',min(thr) if thr else None,'N',newv,'saving',newe-newv,'H6',H6(k))
k34=[(a,3+b) for a in range(3) for b in range(4)]
sp,cyc=spectrum(k34,7,[2]*12); print('k 7 K34 cycle lengths',sp,'N',24-5-1,'saving',24-18,'H6',H6(7))
# ---- sanity of B against recalled extremal numbers ex(n; girth>=g) (memory, heuristic only)
ex5=[0,1,2,3,5,6,8,10,12,15,16,18,21,23,26,28,31,34,38,41,44,47,50,54,57,61,65,68,72,76,80,85]
ex6=[0,1,2,3,4,6,7,9,10,12,14,16,18,21,22,24,26,29,31,34,36,39,42,45,48,52,53,56,58,61,64,67]
ex7=[0,1,2,3,4,5,7,8,9,11,12,14,15,17,18,20,22,23,25,27,29,31,33,36]
for g,ex in ((5,ex5),(6,ex6),(7,ex7)):
    bad=[(n,B(n,g),x) for n,x in enumerate(ex,1) if B(n,g)<x]
    print('girth',g,'cells where B < recalled extremal value:',bad,' slack list',[B(n,g)-x for n,x in enumerate(ex,1)])
# P against table
bad=[(n,r) for (n,r),x in TAB.items() if r>=3 and R.P(n,r)<x]
print('P below table value at',bad)
