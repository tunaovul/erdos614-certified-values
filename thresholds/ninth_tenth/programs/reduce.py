exec(open("thresholds/ninth_tenth/programs/excess.py").read().split("\nif __name__=='__main__':")[0])
inv=[[int(20*B[i][37+j]) for i in range(27)] for j in range(27)]
assert all(20*B[i][37+j]==inv[j][i] for j in range(27) for i in range(27))
verts=[set(v for e in c for v in E[e]) for c in A]
edges=[{i for i,e in enumerate(E) if v in e} for v in range(18)]
def support(Y):
    idx=[i for i,y in enumerate(Y) if y==2]
    if not idx:return 'bridge'
    cs=set.intersection(*(set(A[i]) for i in idx))
    for e in cs:
        if not {0,1}.issubset({y for c,y in zip(A,Y) if e in c}):return 'edge'+str(e)
    for v in set.intersection(*(verts[i] for i in idx)):
        for e in edges[v]:
            if not any(y==0 and v in u and e not in c for u,c,y in zip(verts,A,Y)):return 'at'+str((v,e))
    return 'none'
def fast(rays,par,limit):
    st=monotonic()
    costs=[[2*x for x in col] for col in zip(*rays)]
    mask=[[sum(1<<i for i,w in enumerate(ray) if 2*w<=j) for j in range(limit+1)] for ray in rays]
    assert all(min(w)>=0 for w in rays)
    Hc=list(zip(*H))
    signs=[(sum(1<<j for j,x in enumerate(h) if x>0),sum(1<<j for j,x in enumerate(h) if x<0)) for h in H]
    hits=Counter()
    count=0
    out={}
    def visit(allowed,slack,res):
        nonlocal count
        count+=1
        if count%500000==0 and monotonic()-st>100:raise TimeoutError()
        if not any(res):
            assert min(slack)==max(slack)
            v=limit-slack[0]
            r=next(i for i in range(par,10,2) if (i*42+v)%10==0)
            d=[r+Y[k] for k in P]
            lengths=[sum(x*y for x,y in zip(row,d)) for row in inv]
            if all(x%20==0 for x in lengths):
                x=[u//20 for u in lengths]
                assert 10*sum(x)-42*r==v
                assert all(sum(x[i] for i in c)==r+y for c,y in zip(A,Y))
                if 0<v<8:
                    assert min(x)>=-3
                    assert support(Y)=='none'
                good=support(Y)
                key=v,good[:2]
                hits[key]+=1
                if key not in out:out[key]=x,good
            if v==limit:return
        for a,b in zip(slack,mask):
            allowed&=b[a]
            if not allowed:return
        opts=allowed
        for i,x in enumerate(res):
            if not x:continue
            cand=allowed&signs[i][int(x>0)]
            if not cand:return
            if cand.bit_count()<opts.bit_count():opts=cand
        while opts:
            bit=opts&-opts
            j=bit.bit_length()-1
            Y[j]+=2
            visit(allowed,[a-b for a,b in zip(slack,costs[j])],[a+b for a,b in zip(res,Hc[j])])
            Y[j]-=2
            allowed-=bit
            opts-=bit
    for p in parities():
        Y=[v^par for v in p]
        slack=[limit-sum(x*y for x,y in zip(Y,w)) for w in rays]
        if min(slack)<0:continue
        res=[sum(x*y for x,y in zip(Y,h)) for h in H]
        assert all(x%2==0 for x in res)
        visit((1<<36)-1,slack,[x//2 for x in res])
    print(count,hits,round(monotonic()-st,2),flush=True)
    best=[0,18,16,24,12,20,8,16,14,12]
    for r in range(par,10,2):
        v=best[r]
        for (w,t) in hits:
            if w<v and (w-v)%10==0:assert w in (4,6) and t=='no'
        x,mode=out[v,('ed' if r==8 else 'br')]
        z=[7*y+t for y,t in zip(V,x)]
        assert min(z)>=1 and 10*sum(z)==42*(70+r)+v
        assert all(sum(z[i] for i in c)>=70+r+3 for c in C if c not in A)
        ys=[sum(z[i] for i in c)-70-r for c in A]
        assert min(ys)>=0 and support(ys)==mode
        print(r,v,mode,x)
        if mode!='bridge':
            e=int(mode[4:])
            print('slacks at split',sorted({y for y,c in zip(ys,A) if e in c}))
if __name__=='__main__':
    assert len(P)==27 and len(A)==36 and min(sum(V[i] for i in c) for c in C)==10
    print('circuits, tight, rank', len(C),len(A),len(P))
    rays=dualset(24)
    assert all(max(col)>0 for col in zip(*rays))
    assert all(5*int(line.split()[1])>=26*(int(line.split()[0])-2)-28 for line in open('thresholds/ninth_tenth/programs/short.out').read().splitlines()[1:] if int(line.split()[0])>=78)
    for par,lim in [(1,24),(0,16)]:fast(rays,par,lim)
