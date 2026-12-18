"""Stage-7 extension of ../../verify3.py (derived copy), with the shrink lemma for d<=2 and general rank bounds.
Run:  python3 -B thresholds/q7/ep2/verify7b.py FIRST LAST
Changes: h7, exact rank-7 order bound and rank-8 bound in gir, stage-5/6 values in P, level (7,h7)."""
import os
sys_path_add=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # thresholds/, for verify2.py
import sys
sys.setrecursionlimit(10000)
sys.path.insert(0,sys_path_add)
from verify2 import C,M,P as oldP,exact,graphs,profiles,pop
from math import isqrt
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement

use5=False

def h4(k):return (9*k+3)//4-3+(k%4==3)
def h5(k):return (8*k+2)//3-4+(k%6 in (1,3))
def h6(k):return 3*k-5
def h7(k):return (10*k+2)//3-6+k%2
def r8(k):return -(-21*(h7(k)+6)//20)-7

@lru_cache(None)
def P(n,r):
    if n<r:return C(n)
    if r<=4 or r<=8 and n<=20:return oldP(n,r,3)
    if r>=9 and n<=3*r-7:return (43 if (n,r)==(20,9) else oldP(n,r,3))
    if r>=9 and n<=r-1+h4(r-2):return C(r-1)+n-r+4+(n==r-1+h4(r-2))
    if r>=23 and n<=r-1+h5(r-2):return C(r-1)+n-r+5+(n==r-1+h5(r-2))
    if r>=30 and n<=r-1+h6(r-2):return C(r-1)+n-r+6+(n==r-1+h6(r-2))
    return n*P(n-1,r)//(n-2)

@lru_cache(None)
def gir(v,g):
    if g<=3:return C(v)
    if v<g:return max(v-1,0)
    if 2*v<3*g-2:return v
    if v<2*g-2:return v+1
    if v<h4(g):return v+2
    if 11*(v+4)<27*g or (g>=7 and v<h5(g)):return v+3
    if g>=7 and v<h6(g):return v+4
    if g>=7 and v<h7(g):return v+5
    if g>=7 and v<r8(g):return v+6
    if g>=7 and RANKS:
        r=9
        while r<=RMAX:
            if v<wr(r,g)-r+1:return v+r-2
            r+=1
    cap=v*v//4
    if g>=5:cap=min(cap,isqrt(v*v*(v-1))//2,P(v,4))
    if v<M(g):cap=min(cap,2+gir(v-1,g))
    if g==7 and v==22:cap=min(cap,max(3*v//2,2+gir(v-1,g)))
    if g>=6:cap=min(cap,(v+isqrt(v*v*(2*v-3)))//4)
    return cap


RANKS=True
SHRINK=True
RMAX=400
@lru_cache(None)
def wr(r,g):
    """lower bound for total length W of a connected graph of rank r and girth >= g (g>=7, r>=7):
    W_7 = h7(g)+6; a bridgeless rank-(r+1) kernel has at most 3r paths, delete a longest one."""
    if r==7:return h7(g)+6
    w=wr(r-1,g)
    return -(-3*(r-1)*w//(3*(r-1)-1))

def Ffail(i,mu):
    """least number of missing edges inside a valid i-set from which no unmarked vertex can be removed"""
    best=10**18
    for y in range(0,(mu if mu==2 else 0)+1):
        x0=max(0,-(-(i-mu-y)//2))
        for x in range(x0,i-mu+1):
            val=x*(i-3)+y*(i-2)-C(x+y)
            if val<best:best=val
    return best
@lru_cache(None)
def Fmin(i):return min(Ffail(i,mu) for mu in (0,1,2))
@lru_cache(None)
def r0(t,p):
    """all sizes r0..t admit a valid selection with any marks when at most p edges are missing"""
    i=t
    while i>=4 and Fmin(i)>p:i-=1
    return i
def shrink_girth(m,t,p):
    """girth of the contraction H/S for a closed core S of order t=m-1 or m-2 missing at most p edges"""
    return m-r0(t,p)+1

@lru_cache(4096)
def bridge(v,a,g,h,m):
    return max([gir(v,g)]+[min(C(y),h+y if y<=m else C(y))+gir(v-y+1,g-y) for y in range(3,a)])

def impossible(v,e,forbidden,h=0,m=0):
    a=3
    for g in range(3,v+2):
        if g<=v and g in forbidden:continue
        if a<g and 2*(a-1)==g and e>gir(v,g)+max(C(a-2),v//(a-1)):return True
        if a<g and (a==3 or 2*(a-1)<g) and e>gir(v,g)+C(a-2):return True
        if 3<a<g and g-a>=4 and e>bridge(v,a,g,h,m):return True
        a=g+1
    return False

def local(v,m,h):
    x=m+h
    for j in range(m+1,v+1):x=x*j//(j-2)
    return x

def screen(m,N,d,level,lo,hi):
    t=m-d
    u=N+d-1
    delta=2+(N==level[1](m-2))
    E=C(m-1)+N+level[0]+(delta==3)
    cost=E-hi
    if cost>gir(u+1,d+1):return True
    if SHRINK and d<=2:
        g=shrink_girth(m,t,C(t)-lo)
        if g>=3 and cost>gir(u+1,g):return True
    h=(t-1)//2
    ind=d>=2 or lo>C(t-h)+2*h
    L=u
    if ind:
        L=min(L,(E-lo)//delta)
        while L and C(u)-C(L)+L<cost:L-=1
    j=(t-4)//4+1
    if d>=3 or (d==1 and lo>C(t-j)+3*j):
        L=min(L,u//(delta-1+ind))
        while L and C(u-L)+u-L+L//2+L<cost:L-=1
    b=cost-L
    if b>C(u) or b>local(u,m,hi-t):return True
    small={i for i in range(3,t) if lo>P(t,i)}|{0,t}
    big={i for i in range(3,m) if b>P(u,i)}|{0}
    fu={m-i for i in small if m-i>=3}|set(range(3,d+1))
    if big&fu or impossible(u,b,fu,hi-t,m):return True
    fs={m-i for i in big if m-i>=3}
    if impossible(t,lo,fs):return True
    if lo==hi:return (b,L,small,big,fu,fs)
    return False

def run(first,last,level=(4,h4)):
    stats=Counter()
    left={}
    for m in range(first,last+1):
        k=m-2
        lim=level[1](k)
        prev={4:2*k-2,5:h4(k),6:h5(k),7:h6(k)}[level[0]]
        for N in range(max(prev+1,lim-1),lim+1):
            E=C(m-1)+N+level[0]+(N==lim)
            assert E>2*(m-1+N)-4 and m-1+N<M(m+1)
            stats["endpoints"]+=1
            for d in range(1,m-2):
                t=m-d
                top=C(t)-(2*t-6 if d<=2 else 0)
                stack=[(t,top)]
                stats["values"]+=top-t+1
                while stack:
                    lo,hi=stack.pop()
                    stats["intervals"]+=1
                    ok=screen(m,N,d,level,lo,hi)
                    if ok is True:continue
                    if lo==hi:
                        left[m,N,t,lo]=ok
                        continue
                    mid=(lo+hi)//2
                    stack.extend([(lo,mid),(mid+1,hi)])
    print(level[0],first,last,stats,"left",len(left))
    return left

def signature(adj):
    t=len(adj)
    I,marks=profiles(adj)
    uncovered=set(combinations_with_replacement(range(t),2))-marks[7]
    needed=sum(1<<i for i in {j for pair in uncovered for j in pair})
    cover=set()
    if uncovered:
        for X in range(1,1<<t):
            if X&needed!=needed or pop[X]>7:continue
            if all(pop[adj[i]&X]>=2 for i in range(t) if X>>i&1):
                cover.add(pop[X])
    return frozenset(I),len(marks[6])==C(t+1),not uncovered,frozenset(cover)

def test9(N,t,s,sig):
    I,no3,ind,cover=sig
    u=N+8-t
    delta=N-11
    for l in range(u+1):
        w=u-l
        b=28+N+4+(N==14)-s-l
        if b>local(u,9,s-t):continue
        if any(b>P(u,9-i) for i in I if 9-i>=3):continue
        if impossible(u,b,{9-i for i in I}|{9}):continue
        if no3 and ((delta-1+ind)*l>u or b>C(w)+w+(0 if ind else l//2)):continue
        if ind and b<(delta-1)*l:continue
        cap=0 if ind else C(l)
        for i in cover:
            short=(8-i)**2//4 if 6 in I else C(8-i)
            cap=min(cap,max(l//2,short))
        if b>cap+C(u)-C(l):continue
        if (4 in I or 5 in I) and b>cap+l+3*C(w):continue
        raise AssertionError((N,t,s,sig,l,b))

def finish(left):
    expected={(9,N,t,s) for N in (13,14) for t in (7,8)
              for s in (range(9,13) if t==7 else range(24-N,17))}
    assert set(left)==expected|{(11,17,10,15),(11,18,10,15),(13,23,11,21)}
    for N in (17,18):
        assert {4,5}<=left[11,N,10,15][-1]
    b,L,small,big,fu,fs=left[13,23,11,21]
    assert b>=52 and {7,8,9}<=fu
    assert gir(24,10)+10<52 and gir(10,6)==12
    B=[0,0,1,2]
    for v in range(4,25):
        B.append(max([B[-1]+2,gir(v,10)]+
                     [y*y//4+B[v-y]+(v-y)//3 for y in (4,5,6) if y<=v]))
    print("triangle-free recursion",B)
    assert B[-1]<52
    for t,s in sorted({(t,s) for m,N,t,s in expected}):
        counts=Counter(signature(a) for a in graphs(t,s))
        assert counts
        for N in (13,14):
            if (9,N,t,s) in expected:
                for sig in counts:test9(N,t,s,sig)
        print("t,s,graphs,signatures",t,s,sum(counts.values()),len(counts))

if __name__=="__main__":
    a,b=int(sys.argv[1]),int(sys.argv[2])
    import io,contextlib,time
    t0=time.time(); bad=[]; good=[]
    for m in range(a,b+1):
        with contextlib.redirect_stdout(io.StringIO()): left=run(m,m,(7,h7))
        if left:
            c=Counter((N-h7(m-2),m-t) for (mm,N,t,s) in left)
            print("m",m,"UNRESOLVED (N-H7,d):count",sorted(c.items()),flush=True); bad.append(m)
        else: good.append(m)
        if m%50==0: print(" ..",m,"time",round(time.time()-t0),flush=True)
    print("stage 7, m in",a,b,": fully resolved for",len(good),"values of m; unresolved m:",bad)
