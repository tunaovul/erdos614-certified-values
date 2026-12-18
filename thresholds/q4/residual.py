"""List the surviving singletons of the F- verifier at the orders it cannot certify."""
import q4
from q4 import *
from collections import Counter
q4.ok4m.add(10)
for m in range(11,24):
    k=m-2; N=H4(k)-1; lam=4
    line=[]
    for d in range(1,7):
        if m-d<3: break
        t=m-d; st=Counter(); s0=len(q4.SURV)
        hi=C(t)-(2*t-7)-1 if d<=2 else C(t)
        test(m,N,lam,d,t+1,hi,st,False)
        sv=[(x[3],x[4]) for x in q4.SURV[s0:]]
        fsu=[(x[6],x[7]) for x in q4.SURV[s0:s0+1]]
        line.append((d,sv,fsu))
    print('m=%d k=%d N=%d n=%d E=%d'%(m,k,N,m-1+N,C(m-1)+N+lam))
    for d,sv,fsu in line:
        print('   Z(%d): %s'%(d,'clean' if not sv else 'survivors (s, b>=): %s  first fs,fu=%s'%(sv,fsu)))
    for D0 in range(1,7):
        if all(not sv for d,sv,_ in line[:D0]):
            ch=finish(m,N,lam,D0)
            st=Counter(); s1=len(q4.SURV)
            for d in range(D0+1,m-2): test(m,N,lam,d,m-d,C(m-d),st,True)
            mx=[(x[2],x[3]) for x in q4.SURV[s1:]]
            print('   D0=%d: direct chain %s; max-order survivors (d,s) %s; chains for all r1: %s'%(D0,ch,mx[:8],finish_all(m,N,lam,D0)))
    if all(not sv for d,sv,_ in line[:3]): q4.ok4m.add(m)
