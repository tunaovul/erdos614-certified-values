"""Copy of ../verify2.py with its main switched off: only the bounds and graph lists are imported here."""
from math import isqrt
from functools import lru_cache
from collections import Counter
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

def C(n): return n*(n-1)//2
def J(m): return (3*m-7)//2
def D(m): return m-1+J(m)
def M(g): return (2+g%2)*2**(g//2)-2
def threshold(m,N): return C(m-1)+N+2+(N==J(m))

def read():
    cells={}
    text=(Path(__file__).resolve().parent.parent/"materials"/"exact_1.md").read_text()
    for k,lo,hi,row in re.findall(r'^\| (\d+) \| (\d+)\.\.(\d+) \| ([\d *]+)',text,re.M):
        vals=list(map(int,row.replace('*','').split()))
        assert len(vals)==int(hi)-int(lo)+1
        for n,f in enumerate(vals,int(lo)):
            cells[n,int(k)+2]=C(n)-f
    assert len(cells)==105
    return cells

exact=read()
used={2:set(),3:set()}

@lru_cache(None)
def P(n,r,stage):
    assert r>=3
    if n<r: return C(n)
    if r==3: return n*n//4
    if n<=2*r-3: return C(r-1)+n-r+1+(n==2*r-3)
    if r>=6 and n<=D(r): return C(r-1)+n-r+2+(n==D(r))
    if stage==3 and r>=10 and n<=3*r-7:
        return C(r-1)+n-r+3+(n==3*r-7)
    if (n,r) in exact and n<= (18 if stage==2 else 20):
        used[stage].add((n,r))
        return exact[n,r]
    if r==4: return (n+isqrt(n*n*(4*n-3)))//4
    return n*P(n-1,r,stage)//(n-2)

def U(n,r): return P(n,r,2)

def inputs():
    for r in range(6,10):
        for n in range(2*r-2,D(r)+1):
            assert exact[n,r]==threshold(r,n-r+1)-1
    assert exact[19,9]==41
    # The extra 20,9 base cell from materials2 is not in exact_1.
    for r,first in [(4,5),(5,4),(6,7),(7,9),(8,10)]:
        for N in range(1,first+1):
            s=exact[r-1+N,r]-C(r-1)-N
            assert s==3 if N==first else s<3

def show_used(stage):
    for r in sorted(set(r for n,r in used[stage])):
        cells=sorted((n,exact[n,r]) for n,h in used[stage] if h==r)
        print('P%d extra r=%d:'%(stage,r),cells)

def second():
    counts=[0]*4
    max_steps=0
    instances=Counter()
    for m in range(10,200):
        for N in range(m-1,J(m)+1):
            E=threshold(m,N)
            n=m-1+N
            eps=int(N==J(m))
            assert 2*n-4<E and n<M(m+1)
            assert N+2<2*m-6
            assert N+3-m-eps<=m-5
            assert N-1-eps<=2*m-9
            assert N+3<E-C(m-2)
            assert (3*(m-2)+1)//2==J(m)+1
            for d in range(1,m-6):
                t=m-d
                u=N+d-1
                R=m if d<=2 else t+1
                h=(R+2)//2
                L=R-1-h
                assert 7<=t and h<=t and 2*L<=m-3
                if h>(t+3)//2:
                    assert t<=2*h-4 and 4*(C(h-1)+t-h+1)<t*t
                assert u<M(m-2)
                if d>=3:
                    assert E-u-C(t)>N+3+2*(d-3)
                instances['dense']+=1
                # w<M(g) need only be checked at N=J(m). The edge
                # inequality is weakest there too, since 2N-eps increases.
                if N!=J(m): continue
                for x in range(3,L+1):
                    r=R-x
                    w=u-x+1
                    g=m-1-x
                    assert x+1<=m-3 and 4<=r<=t<=2*r-4
                    assert 3<=w<M(g),(m,N,d,x,w,g,M(g))
                    assert E-u-C(r-1)-t+r-1-C(x)>=2*w-3
                    instances['Moore']+=1
            for t in range(3,m-3):
                w=m-1+N-t+1
                cap=C(t) if t<7 else t*t//4
                assert E>cap+isqrt(w*w*(w-1))//2, (m,N,t)
                counts[0]+=1
            for d in (1,2,3):
                t=m-d
                u=N+d-1
                a,h=4,(m+3)//2
                B=E-u
                s=t*t//4
                steps=0
                while True:
                    b=B-s
                    if all(b>U(u,r) for r in range(a,h+1)):
                        break
                    s1=min([s]+[U(t,m-r) for r in range(3,m-2) if b>U(u,r)])
                    assert s1<s,(m,N,d,s)
                    s=s1
                    steps+=1
                max_steps=max(max_steps,steps)
                counts[1]+=1
                L=m-1-h
                assert 2*L<=m-a
                g=m-a+1
                assert 2*t<3*g-2
                for q in range(3,L+1):
                    g=m-a+2-q
                    w=t-q+1
                    assert g>=3 and w<2*g-2
                    assert C(q)+w+1+U(u,m-q)<B,(m,N,d,q)
                    counts[2]+=1
                A=B-t
                assert A==C(m-2)+1+(N==J(m))
                assert A>U(u,m-2)
                for l in range(m-2,t+1):
                    y=A-C(u-l+1)
                    assert 4*y>l*l,(m,N,d,l)
                    if d==1 and l==m-2:
                        assert 4*(y+2)>(m-1)**2
                    counts[3]+=1
    print('Dense checks:',dict(instances))
    print('Q2 checks (short cores, windows, nonempty unions, growth):',counts)
    print('Maximum number of strict cap reductions:',max_steps)

@lru_cache(None)
def gir(v,g):
    if g<=3: return C(v)
    if v<g: return max(v-1,0)
    if 2*v<3*g-2: return v
    if v<2*g-2: return v+1
    if 4*(v+3)<9*g: return v+2
    cap=v*v//4
    if g>=5:
        cap=min(cap,isqrt(v*v*(v-1))//2,P(v,4,3))
    if v<M(g): cap=min(cap,2+gir(v-1,g))
    return cap

def impossible(v,e,forbidden):
    # Test each forbidden run [a,g-1] at its right endpoint.
    a=3
    for g in range(3,v+2):
        if g in forbidden: continue
        if a<g and (a==3 or 2*(a-1)<g):
            cap=gir(v,g)
            if a>=4: cap+=C(a-2)
            if e>cap: return True
        a=g+1
    return False

def test(m,N,d,lo,hi,stats,mode="q3"):
    if lo>hi:return
    t=m-d
    u=N+d-1
    R=m if d<=2 else t+1
    E=C(m-1)+N+3+(N==2*m-6)
    if mode=="delta": E=C(m-1)+N+3-(m-1)//2
    if mode=="weak": E=C(m-1)+N+2-(m-1)//2
    stats['boxes']+=1
    if d>=4 and E-hi>gir(u+1,d+1):return
    b=E-hi-u
    h=(t-1)//2
    if d>=2 or lo>C(t-h)+2*h:
        # Each lower bound on b gives an upper bound on the number
        # of independent attachments in U (or use the direct maximum).
        L=u
        while L and C(u)-C(L)+L<E-hi:L-=1
        b=E-hi-L
        if mode=="delta": b=max(b,(6*u+4)//5)
        if mode=="small":
            if d>=3:b=max(b,E-hi-u//2)
            b=max(b,(2*(E-hi)+2)//3)
    if b>C(u):return
    small={i for i in range(3,t) if lo>P(t,i,3)}|{0,t}
    big={i for i in range(3,m) if b>P(u,i,3)}|{0}
    fu={j-i for j in range(R,m+1) for i in small if j-i>=3}
    if big&fu or impossible(u,b,fu):return
    fs={j-i for j in range(R,m+1) for i in big if j-i>=3}
    if impossible(t,lo,fs):return
    if lo==hi:
        if (m,N,d,lo)==(10,14,1,12) and {3,4,6}<=fs and mode=="q3":
            stats['nine']+=1
            return
        if mode=="small" and (m,N)==(9,12):
            if (d==1 and lo in [9,11,12,13,16]) or (d==2 and lo in [10,11,12]):
                stats['retained']+=1
                return
        raise AssertionError((mode,m,N,d,lo,b,sorted(fs),sorted(fu)))
    mid=(lo+hi)//2
    test(m,N,d,lo,mid,stats,mode)
    test(m,N,d,mid+1,hi,stats,mode)

def third(end):
    stats=Counter()
    for m in range(10,end):
        for N in (2*m-7,2*m-6):
            E=C(m-1)+N+3+(N==2*m-6)
            assert 2*(m-1+N)-4<E and m-1+N<M(m+1)
            for d in range(1,m-2):
                t=m-d
                u=N+d-1
                if d<=2:
                    A=E-u-t
                    assert A==C(m-2)+2+(N==2*m-6)
                    assert A+(d==2)>P(u,m-2,3)
                    for l in [m-2,m-1]:
                        if d==1 or l==m-1: assert A>l+C(u-l+1)
                    if d==2: assert 2*t+t//2+C(u-t)+3<E
                    lo=t+1
                    hi=C(t)-(2*t-7)-1
                else:
                    lo=t
                    hi=C(t)
                test(m,N,d,lo,hi,stats)
    print('Q3 checks:',dict(stats))

def stability(end):
    # For weak, pad by leaves up to N=m-3 AFTER choosing S.
    # For delta the degree hypothesis is used, so check each N.
    for mode in ['weak','delta']:
        stats=Counter()
        for m in range(6 if mode=='weak' else 10,end):
            h=(m-1)//2
            if mode=='weak':
                assert 5-m<2-h
                test(m,m-3,1,m-1,C(m-1)-(2*m-9)-1,stats,mode)
                continue
            for N in range(m-2,J(m)+1):
                n=m-1+N
                E=C(m-1)+N+3-h
                assert 2*n-4<E and n<M(m+1)
                for d in range(1,m-2):
                    t=m-d
                    u=N+d-1
                    if d<=3:
                        A=E-u-t
                        assert A==C(m-2)+2-h
                        if d==1:
                            assert u<=2*m-8 and A>=P(u,m-2,3)
                            if A==P(u,m-2,3):
                                assert u>=m-1
                        else:
                            assert A>2*u-3
                            assert A+3>P(u,m-2,3) or (m,N,d)==(11,13,3)
                        if d<=2:
                            for l in [m-2,m-1]:
                                assert A>l+C(u-l+1)
                    lo=t+(d<=3)
                    hi=C(t)-(2*t-7)-1 if d<=2 else C(t)
                    test(m,N,d,lo,hi,stats,mode)
        print(mode,dict(stats))

from itertools import combinations,combinations_with_replacement
def graphs(v,e):
    # Fixed total degrees, sorted. Within a class with the same past
    # neighbourhood and target degree, choose a prefix as neighbours.
    a=[0]*v
    bits=[1<<i for i in range(v)]
    def rec(i):
        if i==v:
            yield tuple(a)
            return
        viable=[j for j in range(i+1,v) if d[j]>pop[a[j]]]
        k=d[i]-pop[a[i]]
        if k<0 or k>len(viable):return
        groups={}
        for j in viable:groups.setdefault((d[j],a[j]),[]).append(j)
        def choices(l,k):
            if k==0:
                yield []
                return
            if l:
                h=l[-1]
                for take in range(min(k,len(h))+1):
                    for tail in choices(l[:-1],k-take):yield h[:take]+tail
        for nbr in choices(list(groups.values()),k):
            for j in nbr:
                a[i]|=bits[j];a[j]|=bits[i]
            yield from rec(i+1)
            for j in nbr:
                a[i]^=bits[j];a[j]^=bits[i]
    for d in combinations_with_replacement(range(2,v),v):
        if sum(d)==2*e:yield from rec(0)

pop=[bin(i).count("1") for i in range(512)]
def profiles(a):
    # marks[n] gives pairs of attachments an n-set can support.
    v=len(a)
    cores=set()
    marks=[set() for _ in range(9)]
    for X in range(1<<v):
        n=pop[X]
        if n<3:continue
        low=[i for i in range(v) if (X>>i)&1 and pop[a[i]&X]<2]
        if len(low)>2:continue
        if not low:cores.add(n)
        if n not in (6,7):continue
        inside=[i for i in range(v) if (X>>i)&1]
        if not low:
            marks[n].update(combinations_with_replacement(inside,2))
        elif len(low)==1:
            i=low[0]
            marks[n].add((i,i))
            if a[i]&X:marks[n].update((min(i,j),max(i,j)) for j in inside)
        else:
            i,j=low
            if a[i]&X and a[j]&X:marks[n].add((i,j))
    return cores,marks

def base9():
    stats=Counter()
    for d in range(1,7):
        t=9-d
        lo=t+(d<=2)
        hi=C(t)-(2*t-7)-1 if d<=2 else C(t)
        test(9,12,d,lo,hi,stats,"small")
    print("Order 9 screening:",dict(stats))
    for v,edges in [(8,[9,11,12,13,16]),(7,[10,11,12])]:
        u=20-v
        for s in edges:
            count=0
            for adj in graphs(v,s):
                count+=1
                assert sum(pop[i] for i in adj)==2*s and min(pop[i] for i in adj)>=2
                I,marks=profiles(adj)
                for l in range(u+1):
                    b=44-s-l
                    if any(b>P(u,9-i,3) for i in I if 9-i>=3):continue
                    if impossible(u,b,{9-i for i in I}|{9}):continue
                    if 2*l>u and len(marks[6])==C(v+1):continue
                    if (b<2*l or b>C(u)-C(l)) and len(marks[7])==C(v+1):continue
                    assert v==8 and s==9 and b>=29,(v,s,b,I)
            assert count>0
            print("Order 9 small side:",v,s,count)
    assert 29>P(12,8,3) and 9+C(5)<29

if __name__=='__astra__':
    inputs()
    second()
    show_used(2)
    base9()
    third(300)
    stability(300)
    show_used(3)
    print('All integer checks passed.')

