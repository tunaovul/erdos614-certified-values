# heuristic lower bounds for ex*(N,r) vs the bounds used in Lemma A / IH1 / IH2
import random, itertools, sys, math, time
from math import comb
def run(N, r, iters, seed):
    rnd = random.Random(seed)
    pairs = [(i,j) for i in range(N) for j in range(i+1,N)]
    subs = {p:[] for p in pairs}
    for c in itertools.combinations(range(N), r):
        m = sum(1<<v for v in c)
        for i,j in itertools.combinations(c,2): subs[(i,j)].append((m,c))
    adj = [0]*N; E=set(); best=0
    def bad(i,j):
        for m,c in subs[(i,j)]:
            ok=True
            for v in c:
                if bin(adj[v]&m).count('1')<2: ok=False;break
            if ok: return True
        return False
    for it in range(iters):
        i,j = rnd.choice(pairs)
        if (i,j) in E:
            if rnd.random()<0.12:
                E.discard((i,j)); adj[i]^=1<<j; adj[j]^=1<<i
        else:
            adj[i]|=1<<j; adj[j]|=1<<i
            if bad(i,j): adj[i]^=1<<j; adj[j]^=1<<i
            else:
                E.add((i,j)); best=max(best,len(E))
    return best
def bound(N,r):
    if r==3: return N*N//4
    if N<=2*r-4: return comb(r-1,2)+N-r+1
    if N==2*r-3: return comb(r,2)
    if r==4: return int(N/4*(1+math.sqrt(4*N-3)))
    return comb(N,2)*comb(r,2)//comb(2*r-3,2)   # averaging bound (floor)
t0=time.time()
for N in range(7,12):
    for r in range(4,N+1):
        if comb(N,r)>500: it=20000
        else: it=40000
        b=max(run(N,r,it,s) for s in range(3))
        ub=bound(N,r)
        flag = "VIOLATION" if b>ub else ""
        dense = "(>N^2/4!)" if (r<= (N+3)//2 and b>N*N/4) else ""
        print(N,r,"found",b,"bound",ub,"N^2/4",N*N/4,flag,dense,flush=True)
print(time.time()-t0)
