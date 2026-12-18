import random, fuzz, q4
from q4 import C
from collections import Counter
for dl in (0,1,2,4):
    rng=random.Random(7); st=Counter()
    for T in range(4000):
        m=rng.randrange(5,9); D0=rng.randrange(1,min(4,m-3)+1); n=rng.randrange(m,13)
        fr=range(max(3,m-D0),m)
        g=fuzz.randgraph(n,m,rng,fatrange=fr); cs=fuzz.cores(g,3,m)
        N=n-m+1; lam=g.e-C(m-1)-N+dl; present={fuzz.popc(S) for S in cs}
        for r1 in fr:
            if r1 in present:
                st['calls']+=1; st['chain found']+=bool(q4.finish(m,N,lam,D0,r1))
    print('E raised by',dl,dict(st))
