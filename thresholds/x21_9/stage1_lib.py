"""profile() shared by stage1.py and control.py."""
pc=[bin(i).count("1") for i in range(256)]
def decode(n,words):
    adj=[0]*n
    for j in range(1,n):
        for i in range(j):
            b=j*(j-1)//2+i
            if words[b>>6]>>(b&63)&1: adj[i]|=1<<j; adj[j]|=1<<i
    return adj
def profile(adj):
    """cores: orders of induced cores.  cov[r]: set of unordered mark pairs (a<=b) admitting an r-set X containing
    the marks, every unmarked vertex of X with >=2 neighbours in X, distinct marks >=1 each, a repeated mark >=0."""
    v=len(adj); cores=set(); cov={r:set() for r in range(3,v)}
    for X in range(1,1<<v):
        r=pc[X]
        if r<3: continue
        ins=[i for i in range(v) if X>>i&1]
        low=[i for i in ins if pc[adj[i]&X]<2]
        if len(low)>2: continue
        if not low:
            cores.add(r)
        if r==v: continue
        if not low:
            for x in range(len(ins)):
                for y in range(x,len(ins)): cov[r].add((ins[x],ins[y]))
        elif len(low)==1:
            i=low[0]; cov[r].add((i,i))
            if adj[i]&X:
                for j in ins: cov[r].add((min(i,j),max(i,j)))
        else:
            i,j=low
            if adj[i]&X and adj[j]&X: cov[r].add((i,j))
    return cores,cov
