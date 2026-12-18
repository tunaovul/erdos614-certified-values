import sys
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../..')
import verify3 as V
from verify3 import C,h4,h5,h6,M
from collections import Counter
# (a) 4.3 numeric inequalities for k up to 2000
def cd(a,b): return -(-a//b)
for k in range(7,2001):
    r7=cd(54*k,17)-6
    if k>=7:
        assert h5(k)>h4(k)+1,k            # j=4, d=1
        assert h4(k)+2<M(k) and h4(k)+4+3<h4(k)-1+k+4
    if k>=21:
        assert h6(k)>h5(k)+1 and h5(k)+2<M(k) and h5(k)+5+3<h5(k)-1+k+5
    if k>=28:
        assert r7>h6(k)+1 and h6(k)+2<M(k) and h6(k)+6+3<h6(k)-1+k+6
    # rank bounds must be nondecreasing in j
    assert h4(k)<=h5(k)<=h6(k)<=r7 and 2*k-2<=h4(k)
print('4.3 inequalities ok for k<=2000')
# (b) negative control: at the true extremal values (lambda-1) the extremal configuration d=1, S=K_{m-1} must survive
no=lambda k:-1
rej=0;tot=0
for j,hf,m0 in ((4,h4,9),(5,h5,9),(6,h6,17)):
    for m in range(m0,500):
        k=m-2; t=m-1
        for N,lam in ((hf(k)-1,j-1),(hf(k),j)):
            tot+=1
            r=V.screen(m,N,1,(lam,no),C(t),C(t))
            if r is True: rej+=1; print('CONTROL REJECTED',j,m,N)
print('control: extremal configurations tested',tot,'rejected',rej)
# (c) how much survives at lambda-1 over the full range (non-vacuity), small m
for j,hf,ms in ((4,h4,(9,12,20,40)),(5,h5,(23,40)),(6,h6,(30,40))):
    for m in ms:
        k=m-2;N=hf(k)-1;left=Counter()
        for d in range(1,m-2):
            t=m-d;stack=[(t,C(t))]
            while stack:
                lo,hi=stack.pop()
                ok=V.screen(m,N,d,(j-1,no),lo,hi)
                if ok is True: continue
                if lo==hi: left[d]+=1;continue
                mid=(lo+hi)//2; stack+= [(lo,mid),(mid+1,hi)]
        print('lambda-1 control j',j,'m',m,'N',N,'surviving singletons by d:',dict(left))
# (d) which table cells are consulted by the real run
import verify2
V.gir.cache_clear();V.P.cache_clear();verify2.P.cache_clear();verify2.used[3].clear()
left=V.run(9,499)
V.finish(left)
assert not V.run(23,499,(5,h5))
V.use5=True;V.P.cache_clear()
assert not V.run(30,499,(6,h6))
cells=sorted(verify2.used[3])
print('table cells consulted:',len(cells),'max order',max(n for n,r in cells),'by r:',{r:(min(n for n,q in cells if q==r),max(n for n,q in cells if q==r)) for r in sorted({r for n,r in cells})})
