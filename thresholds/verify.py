"""Verifier of REPORT.md. Run with python3 -B thresholds/verify.py (any working directory). No graph search."""
from functools import lru_cache
from math import isqrt
from pathlib import Path
import re

def C(n):
    return n*(n-1)//2

def J(m):
    return (3*m-7)//2

def D(m):
    return m-1+J(m)

def threshold(m,N):
    return C(m-1)+N+2+(N==J(m))

def read_tables():
    text=(Path(__file__).resolve().parent/'materials'/'exact_1.md').read_text()
    cells={}
    for k,lo,hi,row in re.findall(r'^\| (\d+) \| (\d+)\.\.(\d+) \| ([\d *]+)',text,re.M):
        vals=list(map(int,row.replace('*','').split()))
        assert len(vals)==int(hi)-int(lo)+1
        for n,f in enumerate(vals,int(lo)):
            cells[n,int(k)+2]=C(n)-f
    assert len(cells)==105
    text=(Path(__file__).resolve().parent.parent/'WRITEUP.md').read_text()
    # In rows with a B, the writeup uses the band formula up to n=2k.
    for k,lo,hi,row in re.findall(r'^\| (\d+) \| (\d+)–(\d+) \| ([^\n|]+)',text,re.M):
        k,lo,hi=map(int,(k,lo,hi))
        vals=[]
        if row.startswith('B '):
            vals=[(n-k-1)*k+C(n-k-1) for n in range(lo,2*k+1)]
            row=row.split('**')[1]
        else:
            row=row.split('(')[0].replace('*','')
        vals+=list(map(int,row.split()))
        assert len(vals)==hi-lo+1
        for n,f in enumerate(vals,lo):
            assert cells.setdefault((n,k+2),C(n)-f)==C(n)-f
    assert len(cells)==153, len(cells)
    return cells

exact=read_tables()

def compare():
    within=[]
    outside=[]
    for (n,m),e in sorted(exact.items(),key=lambda x:x[0][::-1]):
        k=m-2
        q=n-k-1
        Q=(k,(3*k+1)//2-1,2*k-2,(9*k+3)//4-3+(k%4==3),
           (8*k+2)//3-4+(k%6 in (1,3)),3*k-5)
        actual=e-C(k+1)-q
        pred=sum(q>=x for x in Q)
        if actual!=pred:
            bucket=within if q<(16*k+4)//5-6 else outside
            bucket.append((k,q,actual,pred))
    print(len(exact),'cells. Disagreements (k,q,actual saving,prediction)')
    print('Inside q range:',within)
    print('Outside q range:',outside)
    for m in range(6,10):
        for N in range(m-2,J(m)+1):
            assert exact[m-1+N,m]==threshold(m,N)-1

@lru_cache(None)
def U(n,r):
    if n<r:
        return C(n)
    if r==3:
        return n*n//4
    if (n,r) in exact:
        return exact[n,r]
    if r==4:
        return (n+isqrt(n*n*(4*n-3)))//4
    if r>=6 and n<=D(r):
        return C(r-1)+n-r+1+(n>=2*r-3)+(n==D(r))
    assert r>=5
    return n*U(n-1,r)//(n-2)

def verify():
    counts=[0]*4
    max_steps=0
    for m in range(10,200):
        for N in range(m-1,J(m)+1):
            E=threshold(m,N)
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
    print('Q2 checks (short cores, windows, nonempty unions, growth):',counts)
    print('Maximum number of strict cap reductions:',max_steps)

if __name__=='__main__':
    compare()
    verify()
