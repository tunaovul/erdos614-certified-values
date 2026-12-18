import math, numpy as np
from fractions import Fraction
from kern import cycles, cmat
from cons import E,w,ROWS,H7
from scipy.optimize import milp, LinearConstraint, Bounds
def T(g): return (10*g+2)//3+(g%2)
cyc=cycles(12,E); assert len(cyc)==109
# H7 formula sanity: ceil(10k/3)-6+[k odd]
for k in range(1,5000): assert H7(k)==math.ceil(Fraction(10*k,3))-6+(k%2) and T(k)==H7(k)+6
# progression test, own cycle list
for r,(k0,mode,e,s) in sorted(ROWS.items()):
    x=[int(t) for t in s.split()]; ok=True; assert sum(x)==T(k0)+(mode=="ident") and k0%6==r
    for c in cyc:
        h=sum(x[i] for i in c)-k0; D=sum(w[i] for i in c)-6
        assert D>=0 and D%2==0
        ok&= h>=0 and h!=2 and not (D==2 and h==0)       # h+aD=2 has a solution a>=0 iff h=2, or h=0 and D=2
        if mode=="ident" and e in c: ok&= h>=1
    if mode=="ident": ok&= x[e]>=2
    print(f"row {r}: k0={k0} {mode} W={sum(x)} progression test (all a>=0):",ok)
# attainment of T(g) on kernel 0 for g=7..12 (then +w gives g+6, W+20 since every cycle has w-length >= 6)
A=cmat(cyc,18)
for g in range(7,13):
    r=milp(np.ones(18),constraints=LinearConstraint(A,g,np.inf),integrality=np.ones(18),bounds=Bounds(0,np.inf))
    x=np.round(r.x).astype(int); assert (A@x>=g).all() and (x>=0).all()
    print(f"g={g}: kernel-0 integer solution with W={x.sum()} (T={T(g)})", "OK" if x.sum()==T(g) else "??")
# rank 8
first=None
for g in range(7,200001):
    R8=-(-21*T(g)//20)-7
    if R8<H7(g)+2: first=g
print("rank-8 bound ceil(21T/20)-7 >= H7+2 fails last at g =",first,"; values g=12,13,28:",[(-(-21*T(g)//20)-7,H7(g)+2) for g in (12,13,28)])
# d=2 count in 4.3 at stage 7
for k in range(28,200001):
    for N,lam in ((H7(k)-1,7),(H7(k),8)):
        ub=(H7(k)-1)+6-1+2*(N+2-(H7(k)-1)); assert ub<N+k+lam
print("d=2 count ok")
# sampling constants (exact rationals for the loss; floats only for the probability)
def moore(g): return 2*2**(g//2)-2 if g%2==0 else 3*2**(g//2)-2
def ok(m,c1=Fraction(70,1000),c2=Fraction(40,1000),tight=False):
    D1=math.floor(c1*m); D2=math.floor(c2*m); n=m-1+H7(m-2)
    assert n<=Fraction(13*m,3)-12
    rho1=(n-m)/(n-1); rho2=m/(2*m-1)
    f1=(m if tight else n)*D1*rho1**(D1-1); f2=(m if tight else 2*m)*D2*rho2**(D2-1)
    loss=(n-2*m)*(D1-1)+(m+1)*(D2-1)
    s=(m-1)*(m-2)//2-loss-(m-1)
    return f1<1 and f2<1 and 1000*s>290*m*m, (f1,f2,s/m/m)
bad=[m for m in range(100,20000) if not ok(m)[0]]; print("sampling (union bound n*D*rho^(D-1)): last failing m =",max(bad),ok(658)[1],ok(657)[1])
bad=[m for m in range(100,20000) if not ok(m,tight=True)[0]]; print("with the sharper expectation m*D*rho^(D-1): last failing m =",max(bad))
best=None
for c1 in range(40,100):
    for c2 in range(10,60):
        b=[m for m in range(100,3000) if not ok(m,Fraction(c1,1000),Fraction(c2,1000),True)[0]]
        mb=max(b) if b else 99
        if best is None or mb<best[0]: best=(mb,c1,c2)
print("best constants (sharper expectation):",best)
# y-inequality with N <= H7 exactly: y(m-y-2) <= 6 + 2.5 y + N/2 - lam  must FAIL for 2 <= y < m/4
worst=None
for m in range(30,5000):
    k=m-2
    for N,lam in ((H7(k)-1,7),(H7(k),8)):
        for y in range(2,(m+3)//4+1):
            lhs=y*(m-y-2); rhs=Fraction(6)+Fraction(5*y,2)+Fraction(N,2)-lam
            if lhs<=rhs: worst=m
        # final: p <= 6+2(d-1)+(N+d-1)/2 - lam <= 2t-7, d=1,2
        for d in (1,2):
            p=6+2*(d-1)+Fraction(N+d-1,2)-lam
            if p>2*(m-d)-7: worst2=m
print("y-inequality holds (i.e. no contradiction) last at m =",worst,"; final p<=2t-7 fails last at m =",worst2)
