"""Referee re-implementation of the chain of q4_finite_1.md section 3.4, written from the text, compared with q4.finish.
P is taken from q4 in a full induction order (ok4m/ok4p filled from the committed log's certified lists)."""
import sys,re,ast
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q4')
import q4
from q4 import C,P,H4
log=open(HERE+'/../../q4/run_10_500.log').read()
cm=ast.literal_eval(re.search(r'^certified F-: (\[.*\])$',log,re.M).group(1))
cp=ast.literal_eval(re.search(r'^certified F\+: (\[.*\])$',log,re.M).group(1))
def attach_lb(E0,u):
    # e(U)+l>=E0, attached set of size l independent: e(U)<=C(u)-C(l). Largest feasible l.
    feas=[l for l in range(u+1) if C(u)-C(l)+l>=E0]
    return E0-max(feas) if feas else C(u)+1
def match(ra,rb,ind_a,ind_b):
    # matching between closed 2-regular cores A (order ra), B (order rb); ind_a: attached set of A is independent
    x=min(ra,rb)
    if ind_a: x=min(x,rb//2)   # A's attached vertices inside B are independent in a 2-regular graph
    if ind_b: x=min(x,ra//2)
    return x
def chain(m,N,lam,D0,first=None):
    E=C(m-1)+N+lam; n=m-1+N; R=[r for r in range(m-D0,m) if r>=3]
    for r1 in R:
        if first is not None and r1!=first: continue
        if first is None and not E>P(n,r1): continue
        u1=n-r1; i1=(r1<=m-2)
        b1=attach_lb(E-r1,u1) if i1 else E-r1-u1
        for r2 in R:
            if r2>u1 or not b1>P(u1,r2): continue
            u2=u1-r2; i2=(r2<=m-2); m12=match(r1,r2,i1,i2)
            b2=E-r1-r2-m12-u2-u2
            for r3 in R:
                if r3>u2 or not b2>P(u2,r3): continue
                w=u2-r3; i3=(r3<=m-2)
                nind=i1+i2+i3
                best=0
                for l in range(w+1):     # l = largest attached set among the independent-type cores
                    best=max(best,C(w)-C(l)+nind*l+(3-nind)*w)
                tot=r1+r2+r3+m12+match(r1,r3,i1,i3)+match(r2,r3,i2,i3)+best
                if tot<E: return (r1,r2,r3)
    return None
diff=0;cnt=0
for m in range(10,500):
    k=m-2
    for N,lam in ((H4(k)-1,4),(H4(k),5)):
        for D0 in range(1,7):
            a=q4.finish(m,N,lam,D0); b=chain(m,N,lam,D0); cnt+=1
            if a!=b: diff+=1; print('DIFF direct',m,N,lam,D0,a,b)
            for r1 in range(max(3,m-D0),m):
                a=q4.finish(m,N,lam,D0,r1); b=chain(m,N,lam,D0,r1); cnt+=1
                if a!=b: diff+=1; print('DIFF first',m,N,lam,D0,r1,a,b)
    if m in cm: q4.ok4m.add(m)
    if m in cp: q4.ok4p.add(m)
print('chain comparisons',cnt,'differences',diff)
