# referee checks against brute force tables e{n}.txt
import sys, itertools
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q4/ep2')
import excl as X, q4
from q4 import C
from collections import Counter
NS=[int(a) for a in sys.argv[1:]]
def load(n):
    best={}; maxE={}
    for line in open('e%d.txt'%n):
        p=line.split()
        if p[0]=='B': best[int(p[1])]=int(p[2])
        if p[0]=='M': maxE[int(p[1]),int(p[2]),int(p[3])]=int(p[4])
    return best,maxE
def estar(best,F):
    fm=sum(1<<r for r in F)
    return max(e for o,e in best.items() if not o&fm)
def know(m,N,lam,dmax=9):
    out={}
    for d in range(1,min(dmax,m-4)+1):
        t=m-d
        smin=max([t+1]+[max(out[m-e])-(d-e)+1 for e in range(1,d)])
        s0=len(q4.SURV)
        q4.test(m,N,lam,d,smin,C(t),Counter(),False)
        sv=[x[3] for x in q4.SURV[s0:]]; del q4.SURV[s0:]
        out[t]=list(range(t,min(smin,C(t)+1)))+sv
    return out
for n in NS:
    best,maxE=load(n)
    # A: edge bounds
    na=0; tightBL=0; nBL=0
    for k in range(1,n-1):
        for F in itertools.combinations(range(3,n+1),k):
            F=frozenset(F); es=estar(best,F); na+=1
            c1=q4.cap(n,F); c2=X.capBL(n,F); c3=X.capP(n,F)
            assert es<=c1 and es<=c2 and es<=c3,(n,sorted(F),es,c1,c2,c3)
            if c2<c1:
                nBL+=1; tightBL+=(c2==es)
    for g in range(3,n+2):
        es=estar(best,range(3,g)); assert es<=X.gir(n,g),(n,g,es,X.gir(n,g))
        print('  gir(%d,%d)=%d exact=%d'%(n,g,X.gir(n,g),es), 'old',X._gir0(n,g))
    print('n=%d A: %d forbidden sets, all bounds valid; capBL strictly better than cap in %d, tight in %d'%(n,na,nBL,tightBL))
    # B: excl without knowledge
    X.ALLOWED.clear(); nb=0; tight=0; wrong=0
    for k in range(0,n-1):
        for F0 in itertools.combinations(range(3,n+1),k):
            ms=list(range(n+1,n+6))
            if F0 and max(F0)>=4: ms.append(max(F0))
            for m in ms:
                F=frozenset(F0)|{m}; es=estar(best,F0)
                X.MEMO.clear(); nb+=1
                if X.excl(n,es,m,F): wrong+=1; print('WRONG',n,sorted(F),m,es)
                if es+1>C(n) or X.excl(n,es+1,m,F): tight+=1
    print('n=%d B: %d hosts, wrong exclusions %d, tight %d'%(n,nb,wrong,tight))
    # C: knowledge + excl on real graphs
    nc=0; wrong=0; nontriv=0; exw=0; nex=0
    for m in range(5,n+1):
        N=n-m+1; Xnm=estar(best,[m])
        for E in range(1,Xnm+1):
            lam=E-C(m-1)-N
            kn=know(m,N,lam)
            for (mm,t,s),em in maxE.items():
                if mm!=m or em<E or t not in kn: continue
                nc+=1
                if s not in kn[t]: wrong+=1; print('KNOWLEDGE WRONG n=%d m=%d E=%d core order %d edges %d allowed %s'%(n,m,E,t,s,kn[t]))
            nontriv+=sum(C(t)-t+1-len(v) for t,v in kn.items())
            X.ALLOWED.clear(); X.ALLOWED.update(kn); X.MEMO.clear(); nex+=1
            if X.excl(n,E,m,frozenset([m])): exw+=1; print('EXCL+KNOWLEDGE WRONG',n,m,E)
            X.ALLOWED.clear()
    print('n=%d C: %d realised (m,E,t,s) checked against knowledge, wrong %d; edge counts ruled out by knowledge in total %d; excl with knowledge on existing hosts: %d runs, wrong %d'%(n,nc,wrong,nontriv,nex,exw))
