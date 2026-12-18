from math import comb, ceil, floor, isqrt
from fractions import Fraction as F
C = lambda v: v*(v-1)//2
def H4(k): return -((-9*k)//4) - 3 + (k % 4 == 3)
def check(m):
    k = m-2; fails = []
    for N in (H4(k)-1, H4(k)):
        lam = 4 + (N == H4(k)); E = C(m-1)+N+lam; n = m-1+N
        def req(name, cond):
            if not cond: fails.append((m, N, name))
        req('Nrange', F(9,4)*m-9 <= N <= F(9,4)*m-6)
        req('n<3.25m', 4*n < 13*m)
        req('H4+5<27k/11-4', 11*(H4(k)+5) < 27*k-44)
        req('E>2n-4', E > 2*n-4)
        # d>=7: s >= E - w*sqrt(w-1)/2 with w=u+1=N+d <= n-2 ; crude version in text
        req('0.36 crude', (E - F(36,100)*m*m) > 0 and (2*(E - F(36,100)*m*m))**2 > F(13,4)**3 * m**3)
        a = -((-m)//5); h = -((-3*m)//5)
        req('a>=100', a >= 100)
        req('interval 2(m-1-h)<=m-a', 2*(m-1-h) <= m-a)
        for r in range(a, h+1):
            # bound when v<=3r-7, v<=2.25m
            v = min(3*r-7, (9*m)//4)
            req('0.19', F(r*r,2)+v+3 < F(19,100)*m*m)
            req('2.93', 100*(3*r-7) >= 293*r and 100*(3*r-8) >= 292*r and 200*(C(r-1)+2*r-3) <= 101*r*r)
        cst = F(101,100)/(2*F(293,100)*F(292,100))
        req('0.06', cst*m*(m-1) < F(6,100)*m*m)
        v = (9*m)//4
        req('0.30', cst*v*(v-1) < F(30,100)*m*m)
        Bmin = C(m-1)-1
        req('I7', F(33,100)*m*m + F(9,2)*m < Bmin)
        req('I8', Bmin - F(19,100)*m*m > F(30,100)*m*m)
        req('I9', Bmin - m - F(8,100)*m*m > F(41,100)*m*m)
        for r in range(ceil(F(60,100)*m), floor(F(79,100)*m)+1):
            pass
        req('I10', F(79*79,20000)*m*m + F(9,4)*m + 3 < F(32,100)*m*m)
        for d in range(1,7):
            u = N+d-1
            req('u<2.25m', 4*u < 9*m)
            req('I11', 3*(m-4) > u+4-lam)
            req('dense x', 3*(m-5)+lam-2 > u+3)
            t = m-d
            req('m2/8', F(m*m,8)+m < F(t*t,4))
        # d>=4 exclusion, all d up to m-7 (t>=7), b<=u+3+max(0,d-6), b>=B-C(t)
        for d in range(4, m-6):
            t = m-d; u = N+d-1; B = E-u
            if d >= 7 and 5*t <= 4*m: break
            req('d>=4', B - C(t) > u+3+max(0,d-6))
            # x>0 exclusion for d>=7, R=t+1
            if d >= 7:
                hh = (t+3)//2
                for x in (3, t-hh):
                    if x >= 3:
                        s_ub = C(t-x)+x
                        req('d>=7 x', B - s_ub > u+3+(d-6)+C(x-1))
        req('lowdeg', 5*(m-6-4)-10 > F(9,4)*m+3)
        req('1.75', F(7,4)*m+18 < 2*m-4)
        # removal
        e1 = E-n; v1 = n-(m-6)
        req('rem v1', v1 <= 3*(m-6)-7 and v1 >= m-6)
        req('rem1', C(m-7)+v1-(m-7)+3 < e1)
        v2 = n-2*(m-6); e2 = E - n - v1
        req('rem v2', v2 <= 3*(m-6)-7)
        req('rem2', C(m-7)+v2-(m-7)+3 < e2)
        v3 = n-3*(m-6)
        req('final', C(v3) + n + v1 + v2 < E)
    return fails
allf = []
for m in range(500, 3001): allf += check(m)
print("failures m in [500,3000]:", allf[:10], len(allf))
# where does each first hold?
for m in range(60, 500):
    f = check(m)
    names = sorted({x[2] for x in f})
    if m % 40 == 0 or m in (495,496,497,498,499): print(m, names)
