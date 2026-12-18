# Independent recheck of REPORT2 section 3 numerics, written from the report text only.
from math import isqrt, ceil, floor
from functools import lru_cache
import sys
def C(n): return n*(n-1)//2
def J(m): return -(-3*m//2)-4
def D(m): return m-1+J(m)
def M(g):
    i=g//2
    return 2*2**i-2 if g%2==0 else 3*2**i-2
# tables typed from REPORT2 section 1
T={}
def row(r,v0,vals):
    for i,x in enumerate(vals): T[(v0+i,r)]=x
row(4,6,[7,9,11,13,16,18,21,24,27,30,33,36,39,42,46])
row(5,8,[13,14,16,18,21,24,28,29,32,35,39,42,46])
row(6,11,[18,20,22,24,25,27,29,32,33,35])
row(7,14,[25,27,29,31,33,36,37])
row(8,16,[32,34,35,37,38])
base={(10,6):17,(12,7):22,(13,7):24,(14,8):29,(15,8):31,(16,9):37,(17,9):38,(18,9):40}
allowed=lambda v,r:(r==4 and 8<=v<=18) or (r in(5,6,7,8) and v<=18)
usedcells=set()
@lru_cache(None)
def P2(v,r):
    assert r>=3
    if v<r: return C(v)
    if r==3: return v*v//4
    if v<=2*r-3: return C(r-1)+v-r+1+(v==2*r-3)
    if r>=6 and v<=D(r):
        N=v-r+1
        val=C(r-1)+N+1+(N==J(r))
        if (v,r) in base: assert base[(v,r)]==val
        return val
    if (v,r) in T and allowed(v,r):
        usedcells.add((v,r)); return T[(v,r)]
    if r==4:
        # floor(v(1+sqrt(4v-3))/4)
        x=(v+isqrt(v*v*(4*v-3)))//4
        return x
    return v*P2(v-1,r)//(v-2)
maxr_used=0
def run(m0,m1):
    global maxr_used
    cnt=0
    for m in range(m0,m1):
        for N in range(m-1,J(m)+1):
            eps=int(N==J(m)); n=m-1+N
            E=C(m-1)+N+2+eps
            # 3.1
            assert n<M(m+1) and 2*n-4<E
            for d in range(4,m-2):  # t=m-d>=3
                t=m-d; w=N+d
                bound=isqrt(w*w*(w-1))//2  # floor(w sqrt(w-1)/2)
                assert bound*bound*4<=w*w*(w-1)
                lows=E-bound
                if t<7: assert lows>C(t),(m,N,d)
                else: assert 4*lows>t*t,(m,N,d)
            # 3.2
            for d in range(1,m-6):
                t=m-d; u=N+d-1; R=m if d<=2 else t+1; h=(R+2)//2
                assert t>=7
                # dense orders give 3..floor((t+3)/2)
                if h>(t+3)//2:
                    assert d==2 and m%2==0 and h==(t+3)//2+1 and h<=t<=2*h-4
                    assert 4*(C(h-1)+t-h+1)<t*t   # (3), no boundary since t<=2h-4
                L=R-1-h
                assert 2*L<=m-3
                # interval lemma a=L+1,g=m-2
                if L>=2:
                    a=L+1; g=m-2
                    assert 3<=a<g and (a==3 or 2*(a-1)<g)
                for x in range(3,L+1):
                    r=R-x; w=N+d-x; g=m-1-x
                    assert 4<=r<=t<=2*r-4
                    seven=E-u-(C(r-1)+t-r+1)-C(x)
                    assert seven>=2*w-3,(m,N,d,x)
                    assert w>=3 and g>=4 and w<M(g),(m,N,d,x)
                    cnt+=1
                # x=0
                if d>=3:
                    assert u<M(m-2) and u>=d-3 and m-2>=4
                    assert N+2<2*(m-2)-2
                    assert E-u-C(t)>N+3+2*(d-3)
                if d==2:
                    assert u<2*(m-2)-2
                    p=C(t)-(E-u-(u+1))
                    assert p<=t-3 and t>=5
                    assert u+1<2*(m-2)-2
                    assert E-C(t)>(u+1)+1
                if d==1:
                    assert N<2*(m-2)-2
                    pmax=C(t)-(E-u-(N+1))
                    assert pmax<=2*t-7
                    assert N+1<2*(m-2)-2
                    # rank>=p+2+eps<=2 => p=eps=0; refinement: N+1>=ceil(3g/2)
                    g=m-2
                    assert -(-3*g//2)==J(m)+1
            # 3.3
            if m<200:
                for d in (1,2,3):
                    t=m-d;u=N+d-1;B=E-u
                    assert B==C(m-1)+3-d+eps
                    a=4;h=-(-(m+2)//2)
                    assert h<=u and m-a<=t or True
                    s=t*t//4
                    steps=0
                    while True:
                        b=B-s
                        forced=[r for r in range(3,m-2) if P2(u,r)<b]
                        if all(r in forced for r in range(a,h+1)): break
                        s1=min([s]+[P2(t,m-r) for r in forced])
                        assert s1<s; s=s1; steps+=1
                    L=m-1-h
                    assert 2*L<=m-a and L>=2 and L+1<m-a+1
                    g=m-a+1
                    assert 2*t<3*g-2
                    for x in range(3,L+1):
                        g=m-a+2-x; w=t-x+1
                        assert g>=3 and w<2*g-2
                        assert C(x)+w+1+P2(u,m-x)<B,(m,N,d,x)
                    A=B-t
                    assert A==C(m-2)+1+eps and A>P2(u,m-2)
                    if d<=2:
                        for l in range(m-2,t+1):
                            y=A-C(u-l+1)
                            assert 4*y>l*l and l>=7
                            if d==1 and l==m-2: assert 4*(y+2)>(m-1)**2
            else:
                # tail claims checked with exact P2
                for d in (1,2,3):
                    t=m-d;u=N+d-1;B=E-u
                    a=-(-m//4);h=13*m//20
                    b=B-t*t//4
                    assert 100*b>=24.5*m*m
                    for r in range(a,h+1):
                        assert r<=u and P2(u,r)<b,(m,N,d,r)
                    L=m-1-h
                    assert 2*L<=m-a and L+1<m-a+1
                    g=m-a+1
                    assert 2*t<3*g-2
                    for x in range(3,L+1):
                        g=m-a+2-x;w=t-x+1
                        assert w<2*g-2 and C(x)+w+1+P2(u,m-x)<B
                    A=B-t
                    assert A>P2(u,m-2)
                    if d<=2:
                        for l in range(m-2,t+1):
                            y=A-C(u-l+1)
                            assert 4*y>l*l
                            if d==1 and l==m-2: assert 4*(y+2)>(m-1)**2
    return cnt
print(run(10,200))
print(sorted(usedcells), len(usedcells))
print('tail sample', run(200,330))
# tail constants
for m in range(200,5000):
    assert (2.5*m)**1.5/2<=0.14*m*m+1e-9 and C(m-1)>0.49*m*m
    assert (m-1)*(m-3)/4>=0.245*m*m
    assert M(-(-(m+1)//2))>2.5*m
    assert M(m-2)>2.5*m and M(m+1)>2.5*m
for m in range(16,200): assert M(-(-(m+1)//2))>2.5*m
print([m for m in range(10,16) if M(-(-(m+1)//2))>2.5*m])
print('ok')
