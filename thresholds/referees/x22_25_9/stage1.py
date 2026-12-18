# own stage 1.  Output: survivors with the author's X_F table; slack needed on X_F.
import sys
from collections import Counter, defaultdict
from itertools import combinations_with_replacement as cwr, combinations
import os; HERE=os.path.dirname(os.path.abspath(__file__))
A=HERE+'/../../x22_25_9/xf/'
C=lambda n:n*(n-1)//2
X9=dict(zip(range(1,22),[0,1,3,6,10,15,21,28,29,30,31,32,33,34,36,37,38,40,41,43,44]))
def XF(F,u):
    if not F: return X9[u]
    return list(map(int,open(A+'F%s.txt'%''.join(map(str,sorted(F)))).read().split()))[u-1]
def load(t):
    for l in open('all_%d.txt'%t):
        a=l.split(); adj=[0]*t
        for p in a[2:]:
            x,y=map(int,p.split('-')); adj[x]|=1<<y; adj[y]|=1<<x
        yield int(a[1]),adj
pc=lambda x:bin(x).count('1')
def prof(t,adj):
    """core orders; for sizes r<=t: is every multiset {a,b} of marks contained in an r-set whose degrees + mark multiplicities are all >=2"""
    need=defaultdict(set); cores=set()
    for X in range(1,1<<t):
        r=pc(X); d={v:pc(adj[v]&X) for v in range(t) if X>>v&1}; low={v:2-x for v,x in d.items() if x<2}
        if not low: cores.add(r)
        if sum(low.values())>2 and not (len(low)==1): continue
        for a,b in cwr(sorted(d),2):
            m=Counter((a,b))
            if all(m[v]>=k for v,k in low.items()): need[r].add((a,b))
    full=t*(t+1)//2
    return frozenset(cores),{r for r in range(1,t+1) if len(need[r])==full}
P={7:[],8:[]}
for t in (7,8):
    for s,adj in load(t):
        if min(map(pc,adj))<2: continue
        P[t].append((s,)+prof(t,adj))
# growth lemma
nd=0
for t in (7,8):
    for s,co,cov in P[t]:
        p=C(t)-s
        if p<=2*t-7:
            nd+=1; assert co>=set(range(3,t+1)) and cov>=set(range(4,t+1)); assert p>t-3 or 3 in cov
print('mindeg>=2 graphs',{t:len(P[t]) for t in P},'dense',nd,'growth lemma ok')
need={}
def run(v,E,verbose=1):
    surv=Counter(); slack={}
    for t in (8,7):
        u=v-t
        for s,co,cov in P[t]:
            if C(t)-s<=2*t-7: continue
            F=frozenset(9-i for i in co if 9-i>=3); al=False
            for l in range(u+1):
                b=E-s-l
                if b<0 or b>C(u): continue
                if 7 in cov:                      # attached set independent, each attached vertex has a neighbour in U (min degree 2)
                    if b<l or b>C(u)-C(l): continue
                    if 6 in cov and 2*l>u: continue
                if b>XF(F,u):
                    if s>(11 if t==8 else 9): slack[F]=min(slack.get(F,99),b-1); 
                    if s>(11 if t==8 else 9): k=(F,u); need[k]=min(need.get(k,99),b-1)
                    continue
                al=True
            if al: surv[t,s]+=1
    c8=max([s for t,s in surv if t==8],default=0); c7=max([s for t,s in surv if t==7],default=0)
    print((v,E),'survivors',sorted(surv.items()),'caps(7,8)=',(max(c7,c8-2),c8))
for v,E in ((22,47),(23,48),(24,50),(25,51)): run(v,E)
print('bounds sufficient for caps (9,11):')
for (F,u),b in sorted(need.items(),key=lambda x:(x[0][1],sorted(x[0][0]))): print('NEED',''.join(map(str,sorted(F))) or '-',u,b,'table',XF(F,u))
if len(sys.argv)>1: run(26,53); [run(*x) for x in ((22,46),(23,47),(24,49),(25,50))]
