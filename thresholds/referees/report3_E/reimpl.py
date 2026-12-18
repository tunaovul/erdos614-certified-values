# Independent re-implementation of REPORT3 section 6 from the text (own table parser, own bounds).
import re, sys
from math import isqrt
from functools import lru_cache
sys.setrecursionlimit(20000)
def C(v): return v*(v-1)//2 if v>0 else 0
def ceil_div(a,b): return -(-a//b)
def H3(k): return 2*k-2
def H4(k): return ceil_div(9*k,4)-3+(1 if k%4==3 else 0)
def H5(k): return ceil_div(8*k,3)-4+(1 if k%6 in (1,3) else 0)
def H6(k): return 3*k-5
def Moore(g):
    i=g//2
    return 2*2**i-2 if g%2==0 else 3*2**i-2
# table: f(n,k) rows from exact_1.md section 2, X = C(n)-f
TAB={}
import os; HERE=os.path.dirname(os.path.abspath(__file__))
txt=open(HERE+'/../../materials/exact_1.md').read()
sec=txt.split('## 2. Full tables')[1].split('## 3.')[0]
for line in sec.splitlines():
    mm=re.match(r'\|\s*(\d+)\s*\|\s*(\d+)\.\.(\d+)\s*\|([^|(]*)',line)
    if mm:
        k,lo,hi=int(mm.group(1)),int(mm.group(2)),int(mm.group(3))
        vals=[int(x) for x in mm.group(4).replace('*',' ').split()]
        assert len(vals)==hi-lo+1,(k,len(vals))
        for n,f in zip(range(lo,hi+1),vals): TAB[n,k+2]=C(n)-f
STAGE5=[False]
def J(r): return ceil_div(3*r,2)-4
@lru_cache(None)
def P2(v,r):  # REPORT2 2.5, stage 3
    if v<r: return C(v)
    if r==3: return v*v//4
    if v<=2*r-3: return C(r-1)+v-r+1+(v==2*r-3)
    if r>=6 and v<=r-1+J(r): return C(r-1)+v-r+2+(v==r-1+J(r))
    if r>=10 and v<=3*r-7: return C(r-1)+v-r+3+(v==3*r-7)
    if (v,r) in TAB and v<=20: return TAB[v,r]
    if r==4: return (v+isqrt(v*v*(4*v-3)))//4
    return v*P2(v-1,r)//(v-2)
@lru_cache(None)
def P(v,r):
    if v<r: return C(v)
    if r in (3,4) or (r<=8 and v<=20): return P2(v,r)
    if r>=9 and v<=3*r-7: return 43 if (v,r)==(20,9) else P2(v,r)
    k=r-2
    if r>=9 and v<=r-1+H4(k): return C(r-1)+(v-r+1)+3+(v-r+1==H4(k))
    if STAGE5[0] and r>=23 and v<=r-1+H5(k): return C(r-1)+(v-r+1)+4+(v-r+1==H5(k))
    return v*P(v-1,r)//(v-2)
@lru_cache(None)
def B(v,g):
    if g<=3: return C(v)
    if v<g: return max(v-1,0)
    A2=ceil_div(3*g,2)-1; A3=2*g-2
    if v<A2: return v
    if v<A3: return v+1
    if v<H4(g): return v+2            # for 4<=g<=6 equals (5)
    if 11*v<27*g-44: return v+3       # (12)
    if g>=7:
        if v<H5(g): return v+3
        if v<H6(g): return v+4
        if v<ceil_div(54*g,17)-6: return v+5
    cap=v*v//4
    if g>=5: cap=min(cap,isqrt(v*v*(v-1))//2,P(v,4))
    if v<Moore(g): cap=min(cap,2+B(v-1,g))
    if (v,g)==(22,7): cap=min(cap,max(33,2+B(21,7)))
    if g>=6: cap=min(cap,(v+isqrt(v*v*(2*v-3)))//4)
    return cap
def L15(v,m,h):
    x=m+h
    for j in range(m+1,v+1): x=j*x//(j-2)
    return x
def runs(v,forb):
    # maximal forbidden runs [a,g-1] inside [3,v]
    out=[];a=None
    for i in range(3,v+1):
        if i in forb:
            if a is None:a=i
        else:
            if a is not None: out.append((a,i));a=None
    if a is not None: out.append((a,v+1))
    return out
def reject_interval(v,e,forb,omega_minus_t=None,m=None):
    for a,g in runs(v,forb):
        if a==3 or 2*(a-1)<g:
            if e>B(v,g)+C(a-2): return True
        if 2*(a-1)==g:
            if e>B(v,g)+max(C(a-2),v//(a-1)): return True
        if a>3 and g-a>=4:
            best=B(v,g)
            for y in range(3,a):
                cy=C(y)
                if m is not None and y<=m: cy=min(cy,y+omega_minus_t)
                best=max(best,cy+B(v-y+1,g-y))
            if e>best: return True
    return False
def node(m,N,d,j,alpha,omega):
    k=m-2; t=m-d; u=N+d-1
    Hj={4:H4,5:H5,6:H6}[j](k)
    jump=(N==Hj); delta=2+jump; lam=j+jump; E=C(m-1)+N+lam
    c=E-omega
    if c>B(u+1,d+1): return True
    i=(t-1)//2
    indep = d>=2 or alpha>C(t-i)+2*i
    ip=(t-4)//4+1
    nopath = d>=3 or (d==1 and alpha>C(t-ip)+3*ip)
    L0=u
    if indep:
        L0=min(L0,(E-alpha)//delta)
        while L0>0 and C(u)-C(L0)+L0<c: L0-=1
    if nopath:
        L0=min(L0,u//(delta-1+(1 if indep else 0)))
        while L0>0 and C(u-L0)+(u-L0)+L0//2+L0<c: L0-=1
    b0=c-L0
    if b0>C(u) or b0>L15(u,m,omega-t): return True
    I={0,t}|{i for i in range(3,t) if alpha>P(t,i)}
    Jset={0}|{i for i in range(3,m) if b0>P(u,i)}
    FU={m-i for i in I if m-i>=3}|set(range(3,d+1))
    FS={m-i for i in Jset if m-i>=3}
    if Jset&FU: return True
    if reject_interval(u,b0,FU,omega-t,m): return True
    if reject_interval(t,alpha,FS): return True
    return False
def stage(j,m0,m1):
    left=[];nodes=0;vals=0;ends=0
    for m in range(m0,m1+1):
        k=m-2
        Hj={4:H4,5:H5,6:H6}[j](k); Hp={4:H3,5:H4,6:H5}[j](k)
        tests=[Hj] if Hj-1==Hp else [Hj-1,Hj]
        for N in tests:
            ends+=1
            for d in range(1,m-2):
                t=m-d
                top=C(t)-(2*t-6 if d<=2 else 0)
                vals+=top-t+1
                st=[(t,top)]
                while st:
                    a,w=st.pop(); nodes+=1
                    if node(m,N,d,j,a,w): continue
                    if a==w: left.append((m,N,t,a)); continue
                    mid=(a+w)//2
                    st+= [(a,mid),(mid+1,w)]
    return ends,vals,nodes,sorted(left)
if __name__=='__main__':
    hi=int(sys.argv[1]) if len(sys.argv)>1 else 499
    e,v,n,l=stage(4,9,hi); print('stage4',e,v,n,len(l),l,flush=True)
    e,v,n,l=stage(5,23,hi); print('stage5',e,v,n,len(l),l,flush=True)
    STAGE5[0]=True; P.cache_clear()
    e,v,n,l=stage(6,30,hi); print('stage6',e,v,n,len(l),l,flush=True)
