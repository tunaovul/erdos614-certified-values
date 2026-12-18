import math, itertools
from cons import H4,H5,H6,C
def M(g):
    i=g//2
    return 2*2**i-2 if g%2==0 else 3*2**i-2
def A2(g): return -(-3*g//2)-1
def A3(g): return 2*g-2
def H3(k): return 2*k-2
def R7(g): return -(-54*g//17)-6
Hs={3:H3,4:H4,5:H5,6:H6}
kmin={4:7,5:21,6:28}
fails=[]
def chk(c,msg):
    if not c: fails.append(msg)
for j in (4,5,6):
    Hj=Hs[j]; Hp=Hs[j-1]; nxt={4:H5,5:H6,6:R7}[j]
    for k in range(kmin[j],5000):
        m=k+2
        chk(Hp(k)<Hj(k),("left<right",j,k))
        chk(Hp(k)>=m,("u>=m",j,k))
        # 4.1 existence: E > 2n-4 and n < M(m+1) at both tested endpoints
        for N,lam in ((Hj(k)-1,j),(Hj(k),j+1)):
            n=m-1+N; E=C(m-1)+N+lam
            chk(E>2*n-4,("E>2n-4",j,k,N))
            if m<200: chk(n<M(m+1),("n<M",j,k,N))
            chk(n<4*m,("n<4m",j,k))
        # 4.3 d=1: rank-(j+1) bound > H_j+1
        chk(nxt(k)>Hj(k)+1,("rank j+1 bound",j,k))
        # 4.3 d=2
        if k<200: chk(Hj(k)+2<M(k),("Hj+2<M(k)",j,k))
        chk(Hj(k)+2<=3*k-3,("Hj+2<=3k-3",j,k))
        chk(Hj(k)+j+3<Hj(k)-1+k+j,("d=2 final",j,k))
        for N,lam in ((Hj(k)-1,j),(Hj(k),j+1)):
            # exact: peel N+2-(Hj-1) vertices at cost 2 each, remainder edges <= Hj-1+j-2
            ub=(Hj(k)-1)+(j-1)-1+2*(N+2-(Hj(k)-1)); lb=N+k+lam
            chk(ub<lb,("d=2 exact",j,k,N))
        chk(H5(k)<=8*k/3-7/3+1e-9,("H5<=8k/3-7/3",k))
# M growth
for g in range(7,60): chk(3*M(g+1)>=4*M(g),("M growth",g))
chk(M(7)==22,"M7")
# 4.2 counting: i = ceil((t-2)/2), and at least two free vertices
for t in range(5,3000):
    i=(t-1)//2; chk(i==-(-(t-2)//2),("i",t))
    ip=(t-4)//4+1; chk(t-4*(ip-1)-2>=2,("free",t))
# disconnected combinations, incl designated vertex (+1 on one component, or vertex lies in a component of smaller rank)
def low(r,g): return {1:g,2:A2(g),3:A3(g),4:H4(g),5:H5(g),6:H6(g)}[r]
def parts(n,mx=None):
    mx=mx or n
    if n==0: yield (); return
    for a in range(min(n,mx),0,-1):
        for p in parts(n-a,a): yield (a,)+p
worst={}
for j in (4,5,6):
    for g in range(7,400):
        for p in parts(j):
            if len(p)==1: continue
            tot=sum(low(r,g) for r in p)
            chk(tot>=Hs[j](g)+1,("disconnected",j,g,p,tot))
            worst[j]=min(worst.get(j,10**9),tot-Hs[j](g))
print("disconnected partitions: min (sum of component bounds - H_j) over g=7..399:",worst)
# rank bounds H_j monotone in j (needed when the graph has rank > j: reduce to exactly j) -- trivial
print("failures:",fails[:20],len(fails))
# tightness report
print("tight cases rank(j+1) bound - (H_j+1):",{j:min(({4:H5,5:H6,6:R7}[j](k)-Hs[j](k)-1,k) for k in range(kmin[j],400)) for j in (4,5,6)})
