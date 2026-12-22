# python3 -I thresholds/ninth_tenth/programs/short.py > thresholds/ninth_tenth/programs/short.out
exec(open("thresholds/ninth_tenth/programs/smallcap.py").read())
# For integer m in each row [lo,hi] and n <= C*m^2/1000.
def up(a,b):
    return (a+b-1)//b
def steps(a,b,n):
    j,x,y=0,1,1
    while x<=y*n:
        x,y,j=x*a,y*b,j+1
    return j
def test(m,n,P,A):
    # P / 1000 > 3
    h=2*steps(2*P-1000,1000,n)
    b=m-1
    gap=(b*(b-1)//2-b+1)*1000
    penalty=A*1000-b*min(P,7000)
    spare=gap-P-penalty-(P-1000)*n
    if spare<=0:return (10**8,)
    den=(2*h-3)*1000
    cost=(n+2*A)*den//spare if den*(n-1)>spare else 0
    while (n+A+cost*(cost-1)//2)*den//spare<cost:
        cost=(n+A+cost*(cost-1)//2)*den//spare
    d=steps(P-1000,1000,n)
    e=steps(P-2000,1000,n)
    f=[0]*(2*h)
    for r in range(h-2,-1,-1):
        worst=max([h]+[i+f[r+i] for i in range(1,r+2)])
        for g in range(max(3,r+2),h+1):
            for s in (g-1,g):
                if s<=r+1: continue
                t=r+1
                best=s+4*e-2+f[r+t]
                for w in range(1,min(g-2,r+1)+1):
                    t=w if s==g else s//up(s,w)
                    best=min(best,s+4*d-2+f[r+t])
                worst=max(worst,best)
        f[r]=worst
    return (cost+f[0],h,d,e,spare,cost,f[0])
# Search only for passing endpoints. No monotonicity assumption is needed.
def certificate(m,n,P):
    A,t,h=cap(m,n)
    if not t or t+4>m:return None
    v=128*(t-1)//59  # corrected: largest v with ceil(59v/128)<T
    if A!=7*(m-1)+max(0,choose(v)-7*v):return None
    score=test(m,n,P,A)
    if score[0]>=m:return None
    return (n,P,t,h,A,*score)
print("m n P T h0 A total h d e spare charge support")
for m in range(60,851):
    if m<110: choices=[*range(4200,9601,200),5380]
    elif m<250: choices=range(3600,6100,200)
    elif m<450: choices=range(3100,4300,100)
    else: choices=[3020,3050,3100,3150,3200,3300,3400]
    best=(m-1,)
    for P in choices:
        lo,hi=best[0],m*m//4
        while lo+1<hi:
            n=(lo+hi)//2
            row=certificate(m,n,P)
            if row: best=row;lo=n
            else: hi=n
    assert best[0]>=m
    n=best[0]
    if not dense(m,n):
        lo,hi=m-1,n
        while lo+1<hi:
            k=(lo+hi)//2
            if dense(m,k) and certificate(m,k,best[1]):lo=k
            else:hi=k
        best=certificate(m,lo,best[1]); n=lo
    assert dense(m,n) and best==certificate(m,n,best[1])
    if m>=75: assert n>=5*m-17
    print(m,*best)
