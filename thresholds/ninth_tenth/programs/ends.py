exec(open("thresholds/ninth_tenth/programs/short.py").read().split('print("m n P T')[0])
for m in range(72,78):
    for n in (5*m-17,(26*(m-2)-28+4)//5):
        if not dense(m,n):
            print(m,n,'dense failed')
            continue
        A,t,h=cap(m,n)
        best=min((test(m,n,P,A),P) for P in range(3001,9500))
        print(m,n,A,t,h,best)
        if best[0][0]<m:
            print('passes',certificate(m,n,best[1]))
