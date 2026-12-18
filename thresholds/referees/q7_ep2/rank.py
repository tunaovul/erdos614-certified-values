import sys
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q7/ep2')
from shrink import wr, h7, r0, Fmin
def h4(k):return (9*k+3)//4-3+(k%4==3)
def h5(k):return (8*k+2)//3-4+(k%6 in (1,3))
def h6(k):return 3*k-5
def W(r,g):   # lower bound on number of edges of a connected 2-core of rank r, girth>=g (g>=7)
    if r==1:return g
    if r==2:return -(-(3*g-2)//2)+1
    if r==3:return 2*g
    if r==4:return h4(g)+3
    if r==5:return h5(g)+4
    if r==6:return h6(g)+5
    return wr(r,g)
# 1. bridged kernels: W(a)+W(b) >= W(a+b)?  (two blocks sharing a vertex or joined by a path)
bad=0;minslack=10**9
for g in range(7,700):
    Ws=[None]+[W(r,g) for r in range(1,401)]
    for r in range(8,401):
        m=min(Ws[a]+Ws[r-a] for a in range(1,r//2+1))
        minslack=min(minslack,m-Ws[r])
        if m<Ws[r]: bad+=1
print('bridge subadditivity violations',bad,'min slack',minslack)
# also monotone order
for g in range(7,700):
    o=[wr(r,g)-r+1 for r in range(7,401)]
    assert all(o[i+1]>=o[i] for i in range(len(o)-1)),g
# base case consistent with ranks 6->7 (sanity: W7 >= ceil(18 W6/17)?)
print('W7 vs recursion from W6 holds:',all(W(7,g)>=-(-18*W(6,g)//17) for g in range(7,700)))
# 2. sanity vs known graphs (v, girth, rank): bound must be <= v
known=[('McGee',24,7,13),('Tutte-Coxeter',30,8,16),('(3,9)-cage',58,9,30),('Balaban10',70,10,36),('Balaban11',112,11,57),('Tutte12',126,12,64),
       ('(4,7)-cage',67,7,68),('(4,8)-cage',80,8,81),('(5,8)',170,8,256),('(3,14) rec',384,14,193),('(3,16) rec',960,16,481),('(7,8) gen. quad? no',0,0,0)]
for name,v,g,r in known:
    if v==0: continue
    rr=min(r,400)
    print(name,v,g,r,'bound',wr(rr,g)-rr+1,'OK' if wr(rr,g)-rr+1<=v else 'VIOLATION')
# Heawood subdivided uniformly: girth 6a, v=14+21(a-1), rank 8
for a in range(2,10):
    g=6*a; v=14+21*(a-1); assert wr(8,g)-7<=v,(a,wr(8,g)-7,v)
print('growth: wr(r,g)/g at g=600:',[round(wr(r,600)/600,3) for r in (7,8,9,10,15,20,50,100,400)])
print('r0 samples',r0(28,56),r0(36,72),r0(36,86),r0(100,200),r0(127,291),[Fmin(i) for i in (8,12,16,24)])
