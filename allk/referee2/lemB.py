import itertools, random
def test(n, miss):  # n=m-1 vertices, miss = set of missing edges
    m=n+1
    adj=[set(range(n))-{i} for i in range(n)]
    for (u,v) in miss: adj[u].discard(v); adj[v].discard(u)
    if min(len(a) for a in adj)<2: return 0,0
    cnt=0
    for a in range(n):
        for b in range(a,n):
            for r in range(3,m-1):
                ok=False; base={a,b}; rest=[x for x in range(n) if x not in base]
                for extra in itertools.combinations(rest,r-len(base)):
                    W=base|set(extra)
                    if all(len(adj[w]&W)>=2 for w in extra) and (a==b or (len(adj[a]&W)>=1 and len(adj[b]&W)>=1)):
                        ok=True;break
                cnt+=1
                if not ok: print('VIOLATION',n,miss,a,b,r); return cnt,1
    return cnt,0
tot=0;v=0;g=0
for n in range(4,8):
    E=list(itertools.combinations(range(n),2)); m=n+1
    for k in range(0,m-4+1):
        for miss in itertools.combinations(E,k):
            c,x=test(n,miss); tot+=c; v+=x; g+=(c>0)
    print('n=m-1=',n,'exhaustive done; cores so far',g,'instances',tot,'violations',v,flush=True)
random.seed(5)
for n in range(8,12):
    E=list(itertools.combinations(range(n),2)); m=n+1
    for _ in range(300):
        k=random.choice([m-4,m-4,m-5,random.randint(0,m-4)])
        # adversarial: concentrate missing edges at few vertices
        if random.random()<0.6:
            c0=random.sample(range(n),2); pool=[e for e in E if e[0] in c0 or e[1] in c0]
        else: pool=E
        miss=random.sample(pool,min(k,len(pool)))
        c,x=test(n,miss); tot+=c; v+=x; g+=(c>0)
    print('n=',n,'random done; instances',tot,'violations',v,flush=True)
# sharpness: p = m-3 should fail somewhere
n=7; E=list(itertools.combinations(range(n),2)); f=0
for miss in itertools.combinations(E,5):
    adj=[set(range(n))-{i} for i in range(n)]
    for (u,w) in miss: adj[u].discard(w); adj[w].discard(u)
    if min(len(a) for a in adj)<2: continue
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): c,x=test(n,miss)
    f+=x
print('sharpness: n=7 (m=8) with p=m-3=5 missing edges: failing graphs =',f)
