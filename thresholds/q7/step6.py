# Numerical side conditions for the stage-7 upper bound.
from common import *
def R8lb(k):  # order bound for rank 8, girth k: delete a longest of <= 21 kernel paths
    W7=H7i(k)+6
    return -(-21*W7//20)-7
# U1: rank-8 bound >= H7+2 ; U0: H6 < H7 ; d=2 count
first=None
for k in range(7,20001):
    ok = R8lb(k)>=H7i(k)+2
    if not ok: first=k
print("U1 rank-8 order bound >= H7+2 holds for all k >=",first+1,"(checked to 20000); margin at k=28:",R8lb(28)-H7i(28)-2)
print("H6<H7 from k>=",max(k for k in range(7,2000) if not H6(k)<H7i(k))+1 if any(not H6(k)<H7i(k) for k in range(7,2000)) else 7)
for k in range(28,20001):
    for N,lam in ((H7i(k)-1,7),(H7i(k),8)):
        # d=2: at most N+2 vertices, >= N+k+lam edges; peel to H7-1 vertices (rank <= 6 there)
        ub=(H7i(k)-1)+6-1+2*(N+2-(H7i(k)-1))
        assert ub < N+k+lam
print("U3 (d=2 count) holds for k in 28..20000")
# sampling constants for section 5 with n <= 13m/3 - 11
def moore3(g):  # min-degree-3 Moore bound
    if g%2: return 1+3*(2**((g-1)//2)-1)
    return 2*(2**(g//2)-1)
def sampling_ok(m,c1,c2):
    D1=int(c1*m); D2=int(c2*m)
    n=m-1+H7i(m-2)
    rho1=(n-m)/(n-1); rho2=m/(2*m-1)
    f1=n*D1*rho1**(D1-1); f2=2*m*D2*rho2**(D2-1)
    loss=(n-2*m)*D1+m*D2
    s=(m-1)*(m-2)//2-loss-(m-1)
    return f1<1 and f2<1 and s>0.290*m*m, (f1,f2,s/m/m)
for c1,c2 in ((0.070,0.040),(0.074,0.036),(0.066,0.05)):
    badm=[m for m in range(100,6000) if not sampling_ok(m,c1,c2)[0]]
    print(f"c1={c1} c2={c2}: sampling + s>0.290m^2 hold for all m >= {max(badm)+1} (scanned to 6000)", sampling_ok(max(badm)+1,c1,c2)[1])
# y-inequality: y(m-y-2) <= 5m/3 + 2.5y - lam fails at y=2 for m>18 ; final p <= 5m/3+1 <= 2(m-2)-7 for m>=36
