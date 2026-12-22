def up(a,b):
    return (a+b-1)//b
def choose(v):
    return v*(v-1)//2
def dense(m,n):
    B=choose(m-1)
    b=m-1
    x=B-b-up(26*m*m,100)
    d=up(16*m,100)
    while 2*x>=d*(m-7-d):
        i=m-1
        while 3*i*i-22*i>8*x: i-=1
        h=(m-i-1)//2
        if h<1 or (n+2*x)**h<=n**(h+1):return False
        lo=0
        while (n+2*(lo+1))**h<=n**(h+1):
            lo=2*lo+1
        hi=min(2*lo+1,x)
        while hi-lo>1:
            mid=(lo+hi)//2
            if (n+2*mid)**h<=n**(h+1):lo=mid
            else:hi=mid
        x=lo
    assert 2**(((m-3)//2-3)//2)>n+2*m
    for j in range(1,d):
        deg=n//((m-2-j)//2)
        s=deg*up(j+2,2)
        assert 2**(((m-3)//2-1)//2)>n+s
        if j*(m-6-2*j)<s+j+1: return False
    return True
def cap(m,n):
    b=m-1
    target=choose(b)-b
    for t in range(6,101):
        for h in range(2,(t-2)//2+1):
            den=(t-2*h)*(t-2*h-1)
            A=100*(target-1)-26*m*m
            M=den*(100*n+2*A)-200*(m-t-4)*t*(t-1)
            if M>0 and M**h>n*(den*100*n)**h:
                v=128*(t-1)//59  # corrected: largest v with ceil(59v/128)<T
                return min(26*m*m//100+m,7*b+max(0,choose(v)-7*v)),t,h
    return 26*m*m//100+m,0,0
