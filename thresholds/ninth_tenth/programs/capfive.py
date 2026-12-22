# Reproduce the exact modified function and check only the short endpoints.
source=open("thresholds/ninth_tenth/programs/short.py").read().split('print("m n P T')[0]
source=source.replace('n+2*A','n-b+2*A').replace('n+A+cost','n-b+A+cost')
source=source.replace('2*h-3','5').replace('range(1,r+2)','range(1,min(r+1,5-r)+1)').replace('s<=r+1','s<=min(r+1,5-r)').replace('t=r+1','t=min(r+1,5-r)').replace('min(g-2,r+1)','min(g-2,r+1,5-r)').replace('range(max(3,r+2)','range(max(3,min(r+1,5-r)+1)').replace('score[0]>=m','score[0]>m')
exec(source)
for m in range(67,78):
    k=m-2
    v=[0,18,16,24,12,20,8,16,14,12]
    for n in (5*m-17,m-1+(42*k+v[k%10])//10-9):
        if not dense(m,n):continue
        A,t,h=cap(m,n)
        best=min((test(m,n,P,A),P) for P in range(5000,6400))
        print(m,n,A,t,h,best)
        if best[0][0]<=m:
            assert best[0][1]==6 and certificate(m,n,best[1])
            print('passes',certificate(m,n,best[1]))
