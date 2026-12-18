# Soundness test of the verifier's rejection rules on the 105 EXTREMAL certificates:
# for every closed core S (order m-1, m-2, or maximum order below m) of every extremal graph,
# the rules with E := e(H) must not reject the true (m,N,d,s).
import sys, glob, re, itertools, importlib.util
sys.argv=[sys.argv[0],"0","0"]
import os; HERE=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("fz",HERE+"/fuzz.py")
src=open(HERE+"/fuzz.py").read().split("rng=random.Random")[0]
ns={"__file__":HERE+"/fuzz.py"}; exec(src,ns)
rejected=ns["rejected"]; pc=ns["pc"]
tot=0; tight=0
for f in sorted(glob.glob(HERE+"/../../../exact/certs/H_n*_m*_e*.txt")):
    txt=open(f).read()
    n,m,e=map(int,re.search(r"n=(\d+) m=(\d+) edges=(\d+)",txt).groups())
    if m<6 or n<=m: continue
    adj=[0]*n
    for a,b in re.findall(r"(\d+)-(\d+)",txt.split(":")[1]):
        a=int(a);b=int(b); adj[a]|=1<<b; adj[b]|=1<<a
    assert sum(pc(x) for x in adj)==2*e
    N=n-m+1
    mind=min(pc(a) for a in adj)
    # peel to the 2-core first (cores live there), then enumerate subsets of it
    alive=(1<<n)-1; ch=True
    while ch:
        ch=False
        for v in range(n):
            if alive>>v&1 and pc(adj[v]&alive)<2: alive&=~(1<<v); ch=True
    vs=[v for v in range(n) if alive>>v&1]
    cores={}
    for size in range(3,m+1):
        for comb in itertools.combinations(vs,size):
            X=0
            for v in comb: X|=1<<v
            if all(pc(adj[v]&X)>=2 for v in comb): cores.setdefault(size,[]).append(X)
    assert m not in cores,f
    if not cores: continue
    tmax=max(cores)
    for t,lst in cores.items():
        d=m-t
        if d>2 and t!=tmax: continue
        for X in lst:
            if not all(pc(adj[v]&X)<=1 for v in range(n) if not X>>v&1): continue
            s=sum(pc(adj[v]&X) for v in range(n) if X>>v&1)//2
            r=rejected(m,N,d,s,e); tot+=1
            assert r is None,("UNSOUND",f,m,N,d,s,e,r)
            if rejected(m,N,d,s,e+1) is not None: tight+=1
            if mind>=3: assert rejected(m,N,d,s,e,True) is None,("UNSOUND delta",f)
print("certificates: closed cores checked",tot,"; of these the rules reject E+1 for",tight)
