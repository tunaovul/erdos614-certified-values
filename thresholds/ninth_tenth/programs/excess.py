# Rank-10 tight excess search
exec(open("thresholds/ninth_tenth/programs/dual.py").read().split("\nif __name__==")[0])
def equations():
    R=[]
    for j in T:
        v=[0]*36
        v[j]=-1
        for i,k in enumerate(P):
            v[k]=int(B[i][j])
            assert v[k]==B[i][j]
        assert all(sum(v[i] for i,c in enumerate(A) if e in c)==0 for e in range(27))
        R.append(v)
    return R
H=equations()
def dualset(count):
    rays=[]
    for i in range(count):
        d,z,w,t=solve(E,i)
        ray=tuple(10*w.get(c,0)//d for c in A)
        assert sum(ray)==42 and all(sum(y for c,y in zip(A,ray) if j in c)==10 for j in range(27))
        if ray not in rays:rays.append(ray)
    return rays
def search(rays,par,limit):
    # permitted W defect multiplied by 10
    st=monotonic()
    scores=[[2*x for x in col] for col in zip(*rays)]
    av=list(map(sum,scores))
    Hc=list(zip(*H))
    limits={r:max([j for j in range(0,limit+1,2) if (42*r+j)%10==0],default=-1) for r in range(par,10,2)}
    print("bounds",limits)
    dp=[]
    hits=Counter()
    pass0=Counter()
    count=0
    out={}
    hi=limit
    def visit(allowed,slack,res):
        nonlocal count
        count+=1
        if count%50000==0:
            print("nodes",count,pass0,hits,round(monotonic()-st,1),flush=True)
            if monotonic()-st>35:raise TimeoutError()
        low=min(slack)
        if low<0:return
        if not any(res):
            assert low==max(slack)
            v=limit-low
            r=next(i for i in limits if (i*42+v)%10==0)
            pass0[v]+=1
            lengths=[sum(int(20*B[i][37+j])*(r+Y[k]) for i,k in enumerate(P)) for j in range(27)]
            assert all((20*B[i][37+j]).denominator==1 for i in range(27) for j in range(27))
            if all(x%20==0 for x in lengths):
                x=[u//20 for u in lengths]
                assert 10*sum(x)-42*r==v
                assert all(sum(x[i] for i in c)==r+y for c,y in zip(A,Y))
                good=2 not in Y
                hits[v,good]+=1
                if (v,good) not in out:out[v,good]=x
        if low==0 and sum(slack)==0:return
        # candidates still within all weights
        elig=[]
        for j in allowed:
            if all(a>=b for a,b in zip(slack,scores[j])):elig.append(j)
        if not elig:return
        opts=elig
        for i,x in enumerate(res):
            if not x:continue
            cand=[j for j in elig if x*H[i][j]<0]
            if not cand:return
            if len(cand)<len(opts):opts=cand
        for j in opts.copy():
            Y[j]+=2
            visit(elig,[a-b for a,b in zip(slack,scores[j])],[a+b for a,b in zip(res,Hc[j])])
            Y[j]-=2
            elig.remove(j)
    order=sorted(range(36),key=lambda i:-av[i])
    for p in parities():
        Y=[v^par for v in p]
        slack=[limit-sum(x*y for x,y in zip(Y,w)) for w in rays]
        if min(slack)<0:continue
        res=[sum(x*y for x,y in zip(Y,h)) for h in H]
        assert all(x%2==0 for x in res)
        visit(order,slack,[x//2 for x in res])
    print(count,pass0,hits,round(monotonic()-st,2))
    for key in sorted(out):print(key,out[key])
if __name__=='__main__':
    rays=dualset(20)
    for par in [1,0]:search(rays,par,20)
