"""Referee end-to-end soundness fuzz: feed REAL graphs to q4.test and q4.finish.
For a real m-core-free graph H and a real core S satisfying the mode hypothesis, test() run at
E = e(H) with lo = hi = e(S) must NOT reject (a rejection would be a proof that H does not exist).
Likewise finish() must return None on real graphs satisfying the chain hypotheses."""
import sys, random, itertools
from collections import Counter
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q4')
import q4
from q4 import C

def popc(x): return bin(x).count('1')

class G:
    def __init__(s,n): s.n=n; s.adj=[0]*n; s.e=0
    def add(s,a,b): s.adj[a]|=1<<b; s.adj[b]|=1<<a; s.e+=1
    def rem(s,a,b): s.adj[a]&=~(1<<b); s.adj[b]&=~(1<<a); s.e-=1
    def has(s,a,b): return s.adj[a]>>b&1
    def iscore(s,S):
        x=S
        while x:
            i=(x&-x).bit_length()-1; x&=x-1
            if popc(s.adj[i]&S)<2: return False
        return True
    def einside(s,S):
        return sum(popc(s.adj[i]&S) for i in range(s.n) if S>>i&1)//2

SUBS={}
def subsets(n):
    if n not in SUBS:
        SUBS[n]=[[S for S in range(1<<n) if popc(S)==k] for k in range(n+1)]
    return SUBS[n]

def cores(g,kmin=3,kmax=None):
    kmax=g.n if kmax is None else kmax
    out=[]
    for k in range(kmin,kmax+1):
        for S in subsets(g.n)[k]:
            if g.iscore(S): out.append(S)
    return out

def bad_after_add(g,a,b,m,fatrange=()):
    """would the graph (edge a-b already added) contain an m-core, or a fat core with order in fatrange?"""
    ab=(1<<a)|(1<<b)
    for S in subsets(g.n)[m] if m<=g.n else []:
        if S&ab==ab and g.iscore(S): return True
    for k in fatrange:
        if k>g.n: continue
        for S in subsets(g.n)[k]:
            if S&ab==ab and g.iscore(S) and g.einside(S)>k: return True
    return False

def randgraph(n,m,rng,fatrange=()):
    g=G(n)
    pairs=list(itertools.combinations(range(n),2))
    mode=rng.randrange(6)
    seed=[]
    if mode==0:      # clique seed
        t=rng.randrange(3,m); seed=list(itertools.combinations(range(t),2))
    elif mode==1:    # cycle seeds
        pos=0
        while pos<n-2:
            L=rng.randrange(3,min(m,n-pos)+1) if min(m,n-pos)>=3 else 0
            if L<3 or L==m: break
            seed+= [(pos+i,pos+(i+1)%L) for i in range(L)]; pos+=L
        seed=[tuple(sorted(e)) for e in seed]
    elif mode==2:    # near-clique seed
        t=rng.randrange(3,m); seed=[e for e in itertools.combinations(range(t),2) if rng.random()<0.8]
    for a,b in seed:
        if not g.has(a,b):
            g.add(a,b)
            if bad_after_add(g,a,b,m,fatrange): g.rem(a,b)
    rng.shuffle(pairs)
    stop=rng.choice([1.0,1.0,0.8,0.6])
    for a,b in pairs:
        if g.has(a,b) or rng.random()>stop: continue
        g.add(a,b)
        if bad_after_add(g,a,b,m,fatrange): g.rem(a,b)
    return g

def fuzz_test(trials,seed):
    rng=random.Random(seed); stats=Counter(); viol=0
    for T in range(trials):
        m=rng.randrange(5,10); n=rng.randrange(m,12)
        g=randgraph(n,m,rng)
        cs=cores(g)
        assert not any(popc(S)==m for S in cs)
        N=n-m+1; lam=g.e-C(m-1)-N
        byord=Counter(popc(S) for S in cs)
        below=[S for S in cs if popc(S)<m]
        if not below: stats['nocore']+=1; continue
        tmax=max(popc(S) for S in below)
        for S in below:
            t=popc(S); d=m-t; s=g.einside(S)
            modes=[]
            if not any(byord[j] for j in range(t+1,m+1)): modes.append(True)
            if not any((K&S)==S and K!=S and popc(K)<=m for K in cs): modes.append(False)
            for mo in modes:
                before=len(q4.SURV); st=Counter()
                q4.test(m,N,lam,d,s,s,st,mo)
                stats['calls',mo]+=1
                if len(q4.SURV)==before:
                    viol+=1
                    print('TEST VIOLATION m=%d n=%d d=%d s=%d e=%d maxorder=%s adj=%s S=%s st=%s'%(m,n,d,s,g.e,mo,g.adj,bin(S),dict(st)),flush=True)
                del q4.SURV[before:]
    print('fuzz_test seed',seed,'trials',trials,dict(stats),'violations',viol,flush=True)
    return viol

def fuzz_finish(trials,seed):
    rng=random.Random(seed); stats=Counter(); viol=0
    for T in range(trials):
        m=rng.randrange(5,9); D0=rng.randrange(1,min(4,m-3)+1); n=rng.randrange(m,13)
        fr=range(max(3,m-D0),m)
        g=randgraph(n,m,rng,fatrange=fr)
        cs=cores(g,3,m)
        assert not any(popc(S)==m for S in cs)
        assert not any(popc(S) in fr and g.einside(S)>popc(S) for S in cs)
        N=n-m+1; lam=g.e-C(m-1)-N
        present={popc(S) for S in cs}
        stats['graphs']+=1
        r=q4.finish(m,N,lam,D0)
        stats['direct']+=1
        if r:
            viol+=1; print('FINISH VIOLATION (direct) m=%d n=%d D0=%d e=%d chain=%s adj=%s'%(m,n,D0,g.e,r,g.adj),flush=True)
        for r1 in fr:
            if r1 in present:
                stats['first']+=1
                r=q4.finish(m,N,lam,D0,r1)
                if r:
                    viol+=1; print('FINISH VIOLATION first=%d m=%d n=%d D0=%d e=%d chain=%s adj=%s'%(r1,m,n,D0,g.e,r,g.adj),flush=True)
    print('fuzz_finish seed',seed,'trials',trials,dict(stats),'violations',viol,flush=True)
    return viol

if __name__=='__main__':
    which=sys.argv[1]; trials=int(sys.argv[2]); seed=int(sys.argv[3])
    v=fuzz_test(trials,seed) if which=='test' else fuzz_finish(trials,seed)
