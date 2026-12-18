"""Optional consistency tests for REPORT2.md. Run python3 -B thresholds/audit2.py.
These finite tests are not assumptions in the analytic tails.
"""
from itertools import combinations
from math import isqrt

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

def C(n):
    return n*(n-1)//2

def patterns(edges,order):
    # A used subdivision path must be taken in full. Keep precisely
    # edge sets for which every used endpoint has degree >= 2.
    for mask in range(1,1<<len(edges)):
        deg=[0]*order
        take=[]
        for i,(a,b) in enumerate(edges):
            if mask>>i&1:
                deg[a]+=1
                deg[b]+=1
                take.append(i)
        if 1 not in deg:
            yield take,sum(x>0 for x in deg),max(deg)==2

def check_kernels():
    four=list(combinations(range(4),2))
    bip=[(i,3+j) for i in range(3) for j in range(3)]
    p4=list(patterns(four,4))
    p33=list(patterns(bip,6))
    extras=[[0]*9,[1,0,0,0,1,0,0,0,1],[2,1,0,1,1,0,0,0,1],[0]+[1]*8]
    for k in range(7,1025):
        x=k//2
        y=x if k%2 else x-2
        z=k-x-y
        k4=[x,y,z,z,y,x]
        q3=2*k-2
        q4=(9*k+3)//4-3+(k%4==3)
        share=(k%4==2)
        k33=[k//4+i for i in extras[k%4]]
        assert sum(k4)-2==q3 and sum(k33)-3-share==q4
        if share: assert k33[0]>=2
        for lengths,pat,root in [(k4,p4,False),(k33,p33,share)]:
            for take,t,cycle in pat:
                v=t+sum(lengths[i]-1 for i in take)
                assert v!=k+2,(k,take,lengths)
                if cycle:
                    assert v>=k+(root and 0 in take)
    print('K4 and K3,3 checks: k=7..1024, kernel patterns',len(p4),len(p33))

def check_tails():
    for m in range(200,5001):
        J=(3*m-7)//2
        assert (m-1)*(m-3)*1000>=4*245*m*m
        assert 50*(13*m//20)**2+100*(J+4)<22*m*m
        assert C(m-2)+1-C(m//2+3)>(m-1)**2//4
        if m<300:continue
        h=(68*m+99)//100
        assert 1000*(C(m-1)-m//2)-250*(m-1)**2>=245*m*m
        assert 500*h*h+1000*(2*m+3)<241*m*m
        assert 3*h-7>=2*m-4
        assert C(m-2)+2-m//2>m-2+C((m+2)//2)
        if m<500:continue
        k=m-2
        H=(9*k+3)//4-3+(k%4==3)
        assert 11*(H+9)<27*k
        for N in (H-1,H):
            E=C(m-1)+N+4+(N==H)
            assert 9*m-36<=4*N<=9*m-24
            assert 100*(E-isqrt((13*m//4)**3)//2)>36*m*m
            assert 100*(C(m-1)-1)>49*m*m
            assert 100*((3*m+4)//5)**2+200*(9*m//4+3)<38*m*m
            assert 100*(79*m//100)**2+200*(9*m//4+3)<64*m*m
            n=m-1+N
            for i in [1,2,3]:
                left=n-i*(m-6)
                total_cost=i*n-C(i)*(m-6)
                cap=C(m-7)+left-(m-7)+3 if i<3 else C(left)
                assert E-total_cost>cap
            for d in range(1,7):
                t=m-d
                u=N+d-1
                B=E-u
                assert 4*u<9*m
                if d in (1,2):
                    assert B-C(t)+2*t-6>=2*m-4
                    assert 5*(t-4)-10>u+3+C(t)-B
                if d==3: assert B-C(t)>=2*m-3
                if d>=4: assert B-C(t)>u+3
    print('Selected tail inequalities passed through m=5000')

if __name__=='__main__':
    check_kernels()
    check_tails()
