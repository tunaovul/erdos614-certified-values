# Rank-ten metric exploration. Number vertices in order of introduction.
from itertools import combinations, permutations
from math import gcd
from random import Random
from time import monotonic
def graphs(n,girth):
    A=[[] for _ in range(n)]
    def lex(row):
        code=[tuple(sorted(A[j])) for j in range(row+1)]
        def check(seq,idx,k):
            if k>row:return True
            v=seq[k]
            if len(A[v])!=3:return True
            prior=sorted(idx[x] for x in A[v] if x in idx)
            fresh=[x for x in A[v] if x not in idx]
            z=len(seq)
            cur=tuple(prior+list(range(z,z+len(fresh))))
            if cur!=code[k]: return cur>code[k]
            for p in permutations(fresh):
                if not check(seq+p,idx|{y:z+t for t,y in enumerate(p)},k+1):return False
            return True
        return all(check((v,),{v:0},0) for v in range(n) if len(A[v])==3)
    def recurse(i,seen):
        if i==n:
            yield [(x,y) for x in range(n) for y in sorted(A[x]) if y>x]
            return
        if i>=seen:return
        d=3-len(A[i])
        def nearby(x,k):
            S={x}
            for _ in range(k):
                S.update({y for t in S for y in A[t]})
            return S
        old=[] if not d else [v for v in range(i+1,seen) if len(A[v])<3 and v not in nearby(i,girth-2)]
        for num in range(max(0,seen+d-n),min(d,len(old))+1):
            for p in combinations(old,num):
                if any(y in nearby(x,girth-3) for x,y in combinations(p,2)): continue
                end=seen+d-num
                ns=p+tuple(range(seen,end))
                A[i].extend(ns)
                for v in ns:A[v].append(i)
                if lex(i):yield from recurse(i+1,end)
                for v in ns:A[v].pop()
                if ns:del A[i][-d:]
    yield from recurse(0,1)
def circuits(E):
    n=1+max(map(max,E))
    A=[[] for _ in range(n)]
    for i,(x,y) in enumerate(E):
        A[x].append((y,i));A[y].append((x,i))
    def walk(t,x,S,R):
        for y,i in A[x]:
            if y==t and R and i>R[0]:
                yield tuple(sorted(R+(i,)))
            elif y>t and not S>>y&1:
                yield from walk(t,y,S|1<<y,R+(i,))
    return sorted((C for x in range(n) for C in walk(x,x,0,())),key=lambda c:(len(c),c))
def solve(E,seed=0):
    # dual max packing. Inverse rows scaled by common determinant.
    rng=Random(seed)
    m=len(E)
    cs=circuits(E)
    D=1
    rows=[[int(i==j) for j in range(m)]+[1] for i in range(m)]
    basis=[(i,) for i in range(m)]
    def cost(C):return sum(z[i] for i in C)
    for t in range(250):
        z=[sum(v) for v in zip(*(row for c,row in zip(basis,rows) if len(c)>1))]
        if not z:z=[0]*(m+1)
        a=min(range(m),key=z.__getitem__)
        C=(a,) if z[a]<0 else min(cs,key=cost)
        if len(C)>1 and cost(C)>=D:
            assert min(z)>=0 and z[-1]==sum(z[:-1])
            W={C:r[-1] for C,r in zip(basis,rows) if len(C)>1 and r[-1]}
            assert all(sum(w for c,w in W.items() if i in c)<=D for i in range(m))
            assert sum(W.values())==z[-1] and min(W.values())>0
            return D,z,W,t
        col=[sum(row[i] for i in C) for row in rows]
        a=min((i for i in range(m) if col[i]>0),key=lambda i:(rows[i][-1]/col[i],rng.random()))
        basis[a]=C
        piv=col[a]
        old=rows[a]
        for i in range(m):
            if i!=a:
                rows[i]=[(x*piv-y*col[i])//D for x,y in zip(rows[i],old)]
        D=piv
    raise ValueError
if __name__=='__main__':
    start=monotonic()
    for i,E in enumerate(graphs(18,6)):
        D,z,W,t=solve(E)
        print(i,z[-1],D,t,E,z[:-1])
    print('time',monotonic()-start)

