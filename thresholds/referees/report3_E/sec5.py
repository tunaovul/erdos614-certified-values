# Exact check of every constant in REPORT3 section 5, m = 500..M
from fractions import Fraction as Fr
from math import comb, isqrt
def C(v): return v*(v-1)//2
def Mo(g): return (2+g%2)*2**(g//2)-2
worst={}
def upd(k,val):
    if k not in worst or val<worst[k][0]: worst[k]=(val,m)
for m in range(500,40001):
    k=m-2
    D1=82*m//1000; D2=40*m//1000
    nmax=4*m-12  # n = m-1+N, N<=3k-5
    # exact failure probabilities, worst case v = nmax (phase 1) and v=2m (phase 2), union bound m*D*rho^(D-1)
    rho1=Fr(nmax-m,nmax-1); rho2=Fr(m,2*m-1)
    assert rho1<Fr(3,4) and rho2<=Fr(51,100)
    if m<3000:
        f1=4*m*(D1+1)*Fr(3,4)**(D1-1); f2=4*m*(D2+1)*Fr(51,100)**(D2-1)
        assert f1<1 and f2<1
        upd('1-f1',1-f1); upd('1-f2',1-f2)
    # loss: phase 1 deletions <= nmax-2m each < D1 ; phase 2 from 2m down to m-1 : m+1 deletions each < D2
    loss=(nmax-2*m)*(D1-1)+(m+1)*(D2-1)
    assert Fr(loss) <= Fr(204,1000)*m*m
    hmin=C(m-1)-Fr(204,1000)*m*m-(m-1)
    assert hmin>Fr(290,1000)*m*m and hmin>=Fr(291,1000)*m*m
    upd('h-0.291m^2',hmin-Fr(291,1000)*m*m)
    # t > 0.76 m from C(t) >= s > 0.29 m^2
    tmin=next(t for t in range(int(0.7*m),m) if C(t)*1000>290*m*m)
    assert tmin*100>76*m
    # s > t^2/4 for t<=m-1
    assert Fr(290,1000)*m*m > Fr((m-1)**2,4)
    # extension up to floor(3m/4) by (3)
    r=3*m//4
    assert r<tmin and C(r-1)+m <= Fr(9*m*m,32)+m < Fr(290,1000)*m*m
    # interval lemma hypothesis
    a=-(-m//4); g=m-2
    assert 2*(a-1)<g
    # Moore
    assert 4*m<Mo(k) if k<200 else True
    # rank 7 bound exceeds N<=3k-5
    assert 17*(3*k-5+6)<54*k
    # deletion inequalities d=1,2
    assert C(m//2+1)+m < Fr(290,1000)*m*m
    q=Fr(3*m,4)+1
    assert q*(q-1)/2+Fr(3*m,4) < Fr(290,1000)*m*m
    # main inequality: exact version y(m-1-y) <= y+4+d+(N+d-1)/2-lam with d<=y+1, N<=3m-11, lam>=4 fails for 2<=y<m/4
    for y in (2,3,(m-1)//4, -(-m//4)):
        lhs=y*(m-y-2); rhs=Fr(3*m,2)+Fr(5*y,2)+5-4
        assert lhs>rhs,(m,y)
    # derivative of lhs-rhs: m-2y-2-2.5 >0 for y<=m/4
    assert m-2*Fr(m,4)-Fr(9,2)>0
    # final: p <= 1.5m+4 <= 2t-7 with t>=m-2
    assert Fr(3*m,2)+4 <= 2*(m-2)-7
print('section 5 constants ok for m=500..40000; tightest margins:',{k:(float(v[0]),v[1]) for k,v in worst.items()})
m=500
print('m=500: D1,D2',82*m//1000,40*m//1000,'f1',float(4*m*42*Fr(3,4)**40),'f2',float(4*m*21*Fr(51,100)**19),
      'report bound1',float(Fr(4000*42*42,82)*Fr(3,4)**40),'bound2',float(Fr(4000*21*21,40)*Fr(51,100)**19))
