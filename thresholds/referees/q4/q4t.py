"""Finite verifier for the fourth threshold of Erdos #614 (setting F).
Run: python3 -B q4.py [m_lo m_hi D0]   (assertions must be enabled)
See ../../q4/PROOF.md for the statement each check supports."""
import sys, re
from math import isqrt
from functools import lru_cache
from collections import Counter
from pathlib import Path
sys.setrecursionlimit(100000)
if not __debug__: raise RuntimeError("Assertions must be enabled")

def C(n): return n*(n-1)//2
def J(m): return (3*m-7)//2
def D(m): return m-1+J(m)
def M(g): return (2+g%2)*2**(g//2)-2
def H4(k): return -(-9*k//4)-3+(k%4==3)

def read():
    cells={}
    text=(Path(__file__).resolve().parent.parent.parent/"materials"/"exact_1.md").read_text()
    for k,lo,hi,row in re.findall(r'^\| (\d+) \| (\d+)\.\.(\d+) \| ([\d *]+)',text,re.M):
        vals=list(map(int,row.replace('*','').split()))
        assert len(vals)==int(hi)-int(lo)+1
        for n,f in enumerate(vals,int(lo)):
            cells[n,int(k)+2]=C(n)-f
    assert len(cells)==105
    cells[20,9]=43          # REPORT2 section 8
    return cells
exact=read()
ok4m=set()   # orders r for which F- (saving <=3 at N=H4-1) is certified
ok4p=set()   # orders r for which F+ (saving <=4 at N=H4) is certified
used=set()

@lru_cache(None)
def P(n,r):
    """Upper bound for X(n,r). Only called with r below the order m in progress."""
    assert r>=3
    if n<r: return C(n)
    if r==3: return n*n//4
    if n<=2*r-3: return C(r-1)+n-r+1+(n==2*r-3)
    if r>=6 and n<=D(r): return C(r-1)+n-r+2+(n==D(r))
    if r>=10 and n<=3*r-7: return C(r-1)+n-r+3+(n==3*r-7)
    if r in ok4m and n<=r-2+H4(r-2): return C(r-1)+n-r+4
    if r in ok4p and n==r-1+H4(r-2): return C(r-1)+n-r+5
    if (n,r) in exact and n<=20:
        used.add((n,r)); return exact[n,r]
    if r==4: return (n+isqrt(n*n*(4*n-3)))//4
    return n*P(n-1,r)//(n-2)

def H4g(g): return H4(g) if g>=7 else -(-9*g//4)-3

@lru_cache(None)
def gir(v,g):
    """Upper bound on edges of a graph on v vertices with girth >= g."""
    if g<=3: return C(v)
    if v<g: return max(v-1,0)
    if 2*v<3*g-2: return v
    if v<2*g-2: return v+1
    if v<H4g(g): return v+2
    cap=v*v//4
    if g>=5:
        cap=min(cap,isqrt(v*v*(v-1))//2,P(v,4))
        # rank lemma R: rank >= 4+j forces v >= H4g+j while 2*(rank-1) < M(g)
        bmax=4+(v-H4g(g))
        if 2*bmax<M(g): cap=min(cap,v-1+bmax)
    if v<M(g): cap=min(cap,2+gir(v-1,g))
    return cap

def cap(v,forbidden):
    """Upper bound on edges of a v-vertex graph with no core order in `forbidden` (interval lemma (4))."""
    best=C(v)
    a=3
    for g in range(3,v+2):
        if g<=v and g in forbidden: continue
        if a<g and (a==3 or 2*(a-1)<g):
            c=gir(v,g)
            if a>=4: c+=C(a-2)
            best=min(best,c)
        a=g+1
    return best
def impossible(v,e,forbidden): return e>cap(v,frozenset(forbidden)) if False else e>cap(v,forbidden)

def nopath(t,pmax,q):
    """Deletion lemma DL: a core on t vertices with at most pmax missing edges has, for any two marks,
    q unmarked vertices whose removal leaves every vertex with >=2 neighbours (marks keep all needed)."""
    if q<=0: return True
    if t-q-2<=0: return False
    nu=0
    while nu+1<=t and nu+1<=t-q-2 and (nu+1)*(t-q-2)-C(nu+1)<=pmax: nu+=1
    if nu+1<=t and nu+1>t-q-2: return False   # counting bound no longer monotone
    if not t*(t-2*q-3)>2*pmax: return False     # the concave count must exceed pmax up to nu=t
    return t-nu*(q+2)-2>=q

SURV=[]
TR=[]
LAMOFF=0
FIXMAX=64   # the fixpoint rule is only run below this order (it is slow and was never decisive above)
def test(m,N,lam,d,lo,hi,stats,maxorder):
    """Exclude a core S of order t=m-d with lo<=e(S)<=hi.
    maxorder=False: hypothesis Z(d') for d'<d, e(S)>t: no core containing S has order in [t+1,m].
    maxorder=True : no core at all of order in [t+1,m]."""
    if lo>hi: return
    t=m-d; u=N+d-1
    E=C(m-1)+N+lam
    stats['boxes']+=1
    if d>=4 and E-hi>gir(u+1,d+1): TR.append((d,lo,hi,maxorder,'rule1 contraction girth',E-hi,gir(u+1,d+1))); return
    b=E-hi-u
    h=(t-1)//2
    if d>=2 or lo>C(t-h)+2*h:
        L=u
        while L and C(u)-C(L)+L<E-hi: L-=1
        b=E-hi-L
    if b>C(u): TR.append((d,lo,hi,maxorder,'b>C(u)',b)); return
    small={i for i in range(3,t) if lo>P(t,i)}|{0,t}
    big={i for i in range(3,m) if b>P(u,i)}|{0}
    if maxorder:
        fu={j-i for j in range(t+1,m+1) for i in small if j-i>=3}
    else:
        fu={m-i for i in small if m-i>=3}|{j for j in range(3,d+1)}
    if big&fu: TR.append((d,lo,hi,maxorder,'big&fu',b,sorted(big&fu))); return
    if impossible(u,b,fu): TR.append((d,lo,hi,maxorder,'cap U',b,cap(u,fu),sorted(fu))); return
    if maxorder:
        fs={j-i for j in range(t+1,m+1) for i in big if j-i>=3}
    else:
        fs={m-i for i in big if m-i>=3}
    if impossible(t,lo,fs): TR.append((d,lo,hi,maxorder,'cap S',lo,cap(t,fs),sorted(fs))); return
    # TU rule: no path on 2 or 3 outside vertices with both ends attached to S
    if d<=3 and nopath(t,C(t)-lo,2-d) and nopath(t,C(t)-lo,3-d):
        base=E-hi-u; cu=cap(u,fu)
        if all(base>cap(w,fu) or base+w>cu for w in range(u+1)):
            stats['TU']+=1; TR.append((d,lo,hi,maxorder,'TU',base,cu,sorted(fu))); return
    # Fixpoint rule: an order i is mandatory on a side if the edge lower bound exceeds every
    # bound for graphs avoiding the already forbidden orders together with i.
    def capP(v,F):
        c=cap(v,F)
        for r in F:
            if 3<=r<=v: c=min(c,P(v,r))
        return c
    fs=set(fs); fu=set(fu)
    for _ in range(4*m if m<FIXMAX else 0):
        if lo>capP(t,fs) or b>capP(u,fu):
            stats['fix']+=1; TR.append((d,lo,hi,maxorder,'fix')); return
        nsmall={i for i in range(3,t) if i not in fs and lo>capP(t,fs|{i})}|{0,t}
        nbig={i for i in range(3,min(u,m-1)+1) if i not in fu and b>capP(u,fu|{i})}|{0}
        if maxorder:
            nfu={j-i for j in range(t+1,m+1) for i in nsmall if j-i>=3}
            nfs={j-i for j in range(t+1,m+1) for i in nbig if j-i>=3}
        else:
            nfu={m-i for i in nsmall if m-i>=3}|{j for j in range(3,d+1)}
            nfs={m-i for i in nbig if m-i>=3}
        if nfu<=fu and nfs<=fs: break
        fu|=nfu; fs|=nfs
    if lo==hi:
        stats['survive']+=1
        SURV.append((m,N,d,lo,b,maxorder,sorted(fs),sorted(fu)))
        return
    mid=(lo+hi)//2
    test(m,N,lam,d,lo,mid,stats,maxorder)
    test(m,N,lam,d,mid+1,hi,stats,maxorder)

def finish(m,N,lam,D0,first=None):
    """Given Z(1..D0): every core of order in [m-D0,m-1] is 2-regular and closed.
    Return a successful chain (r1,r2,r3) or None."""
    E=C(m-1)+N+lam; n=m-1+N
    rng=range(max(3,m-D0),m)
    def Lb(E0,u):   # lower bound on e(U) when the attached set is independent and e(U)+attached>=E0
        L=u
        while L and C(u)-C(L)+L<E0: L-=1
        return E0-L
    for r1 in ([first] if first else rng):
        if not (first or E>P(n,r1)): continue
        d1=m-r1; u1=n-r1
        b1=Lb(E-r1,u1) if d1>=2 else E-r1-u1
        for r2 in rng:
            if not (r2<=u1 and b1>P(u1,r2)): continue
            d2=m-r2; u2=u1-r2
            def mm(ra,da,rb,db):
                x=min(ra,rb)
                if da>=2: x=min(x,rb//2)
                if db>=2: x=min(x,ra//2)
                return x
            m12=mm(r1,d1,r2,d2)
            b2=E-r1-r2-m12-2*u2
            for r3 in rng:
                if not (r3<=u2 and b2>P(u2,r3)): continue
                d3=m-r3; w=u2-r3
                c1=(d1==1)+(d2==1)+(d3==1); c2=3-c1
                tot=r1+r2+r3+m12+mm(r1,d1,r3,d3)+mm(r2,d2,r3,d3)+C(w)+c1*w+max(c2*l-C(l) for l in range(w+1))
                if tot<E: return (r1,r2,r3)
    return None

def finish1(m,N,lam,D0,r1): return finish(m,N,lam,D0,r1)
def finish_all(m,N,lam,D0):
    """Every possible order r1 of the first core must admit a chain."""
    out=[]
    for r1 in range(max(3,m-D0),m):
        ch=finish1(m,N,lam,D0,r1)
        if not ch: return None
        out.append(ch)
    return out

def run(mlo,mhi,D0max,verbose=True):

    for m in range(mlo,mhi):
        k=m-2
        if m==10 and LAMOFF==0:
            ok4m.add(10)   # N=H4-1=14=2m-6: saving 3 is Theorem 2 of REPORT2
        res={}
        for N,lam in ((H4(k)-1,4+LAMOFF),(H4(k),5+LAMOFF)):
            E=C(m-1)+N+lam; n=m-1+N
            assert 2*n-4<E and n<M(m+1)
            best=None
            for D0 in range(1,min(D0max,m-4)+1):
                stats=Counter(); s0=len(SURV)
                for d in range(1,D0+1):
                    t=m-d
                    hi=C(t)-(2*t-7)-1 if (d<=2 and LAMOFF>=0) else C(t)
                    test(m,N,lam,d,t+1,hi,stats,False)
                    if len(SURV)>s0: break
                if len(SURV)>s0:
                    best=('Zfail',D0,SURV[s0:]); del SURV[s0:]; break
                ch=finish(m,N,lam,D0)
                if ch:
                    best=('ok',D0,ch,stats['boxes']); break
                # otherwise: a maximum-order core below m exists; exclude orders below m-D0,
                # then every admissible first order must lead to a successful chain
                s1=len(SURV)
                for d in range(D0+1,m-2):
                    test(m,N,lam,d,m-d,C(m-d),stats,True)
                    if len(SURV)>s1: break
                if len(SURV)>s1:
                    best=('maxfail',D0,SURV[s1:][:3]); del SURV[s1:]; continue
                ch=finish_all(m,N,lam,D0)
                if ch:
                    best=('ok*',D0,ch,stats['boxes']); break
                best=('nofinish',D0)
            res[N]=best
        a,b=res[H4(k)-1],res[H4(k)]
        if a[0][:2]=='ok': ok4m.add(m)
        if a[0][:2]=='ok' and b[0][:2]=='ok': ok4p.add(m)
        if verbose or a[0][:2]!='ok' or b[0][:2]!='ok':
            def sh(x):
                if x[0] in('Zfail',): return 'Zfail D0=%d n=%d first=%s'%(x[1],len(x[2]),x[2][:3])
                return str(x)
            print('m=%d k=%d  F-: %s | F+: %s'%(m,k,sh(a),sh(b)),flush=True)
    print('certified F-:',sorted(ok4m)); print('certified F+:',sorted(ok4p))
    print('not certified F-:',[m for m in range(mlo,mhi) if m not in ok4m]); print('not certified F+:',[m for m in range(mlo,mhi) if m not in ok4p])
    print('table cells used:',sorted(used))

if __name__=='__main__':
    a=list(map(int,sys.argv[1:]))
    if len(a)>3: LAMOFF=a[3]
    run(a[0] if a else 10, a[1] if len(a)>1 else 40, a[2] if len(a)>2 else 6, verbose=len(a)<=4)
