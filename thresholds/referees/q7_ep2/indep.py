# Referee: (1) band cells left by the stage-7 screen WITHOUT the shrink test are each rejected by an independent
# implementation of the shrink test; (2) robustness variants.  Run with python3 -B (any working directory).
import sys,io,contextlib
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q7/ep2')
import verify7b as V
from collections import Counter
C=V.C
def F(i):
    best=None
    for mu in (0,1,2):
        for y in ((0,1,2) if mu==2 else (0,)):
            for x in range(max(0,-(-(i-mu-y)//2)),i-mu+1):
                val=x*(i-3)+y*(i-2)-C(x+y)
                if best is None or val<best: best=val
    return best
def myr0(t,p):
    r=t
    while r>3 and F(r)>p: r-=1     # F(i)>p for all r<i<=t
    return r
def W(r,g):
    w=V.h7(g)+6
    for q in range(7,r): w=-(-3*q*w//(3*q-1))
    return w
def maxrank(v,g):   # largest rank possible on v vertices at girth g>=7 by the rank bounds (>=7 only)
    r=7
    while r<2000 and v>=W(r,g)-r+1: r+=1
    return r-1      # rank r impossible
mode=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3])
if mode=='band':
    V.SHRINK=False; tot=0; notclosed=0; worst=None
    for m in range(a,b+1):
        with contextlib.redirect_stdout(io.StringIO()): left=V.run(m,m,(7,V.h7))
        for (mm,N,t,s) in left:
            d=m-t; tot+=1
            if d>2: notclosed+=1; print('non d<=2 survivor',m,N,t,s); continue
            p=C(t)-s; E=C(m-1)+N+7+(N==V.h7(m-2)); u=N+d-1
            g=m-myr0(t,p)+1; v=u+1; rank=E-s-v+1
            if g<7 or rank<=maxrank(v,g) if g>=7 else True:
                notclosed+=1
                if notclosed<10: print('NOT closed by independent shrink',m,N,t,s,'p',p,'g',g)
            else:
                sl=rank-maxrank(v,g)
                if worst is None or sl<worst[0]: worst=(sl,m,N,t,s,p,g,rank,maxrank(v,g))
        if m%100==0: print('..',m,tot,notclosed,flush=True)
    print('band: m',a,b,'survivors without shrink',tot,'not closed by independent shrink test',notclosed,'least rank slack',worst)
else:
    # variants: delta added to r0 ; paths constant
    dl=int(sys.argv[4]); extra=int(sys.argv[5])
    r0o=V.r0
    V.shrink_girth=lambda m,t,p:m-min(t,r0o(t,p)+dl)+1
    def wr(r,g):
        w=V.h7(g)+6
        for q in range(7,r): w=-(-(3*q+extra)*w//(3*q+extra-1))
        return w
    from functools import lru_cache
    V.wr=lru_cache(None)(wr)
    bad=[]
    for m in range(a,b+1):
        with contextlib.redirect_stdout(io.StringIO()): left=V.run(m,m,(7,V.h7))
        if left: bad.append(m)
    print('variant r0+%d, paths 3r+%d: unresolved m in %d..%d:'%(dl,extra,a,b),bad)
