"""Sensitivity of the fuzz: (1) rejection rate when E is raised by 1..3 (should be substantial if rules bite
near real graphs); (2) mutations of q4 that should be caught."""
import sys, random
from collections import Counter
import fuzz, q4
from q4 import C
def run(trials,seed,dl=0,mut=None):
    rng=random.Random(seed); st=Counter()
    for T in range(trials):
        m=rng.randrange(5,10); n=rng.randrange(m,12)
        g=fuzz.randgraph(n,m,rng); cs=fuzz.cores(g)
        N=n-m+1; lam=g.e-C(m-1)-N+dl
        byord=Counter(fuzz.popc(S) for S in cs)
        for S in cs:
            t=fuzz.popc(S); d=m-t; s=g.einside(S)
            if t>=m: continue
            modes=[]
            if not any(byord[j] for j in range(t+1,m+1)): modes.append(True)
            if not any((K&S)==S and K!=S and fuzz.popc(K)<=m for K in cs): modes.append(False)
            for mo in modes:
                b=len(q4.SURV); c=Counter(); q4.test(m,N,lam,d,s,s,c,mo)
                st['calls']+=1; st['rej']+=len(q4.SURV)==b; st['TU']+=c['TU']; st['fix']+=c['fix']; del q4.SURV[b:]
    return dict(st)
print('baseline       ',run(3000,5))
for dl in (1,2,3): print('E raised by',dl,run(3000,5,dl))
# mutations
orig=q4.nopath
q4.nopath=lambda t,p,q: True
print('mut nopath=True ',run(3000,5)); q4.nopath=orig
origcap=q4.cap
q4.cap=lambda v,F: origcap(v,F)-1
print('mut cap-1       ',run(3000,5)); q4.cap=origcap
origP=q4.P
q4.P=lambda n,r: origP(n,r)-1 if n>=r else origP(n,r)
print('mut P-1         ',run(3000,5)); q4.P=origP
origgir=q4.gir
q4.gir=lambda v,g: origgir(v,g)-1 if v>=g>3 else origgir(v,g)
print('mut gir-1       ',run(3000,5)); q4.gir=origgir
