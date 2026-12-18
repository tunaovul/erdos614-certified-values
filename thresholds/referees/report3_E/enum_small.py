# Independent enumeration of all graphs on 7 and 8 vertices (vertex extension + canonical dedupe up to 7 vertices),
# then compare the set of signatures per (t,s) with Astra's generator, and rerun test9 on every signature found.
import sys, itertools
from collections import Counter, defaultdict
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../..')
import verify3 as V
pc=[bin(i).count('1') for i in range(512)]
def canon(adj):
    n=len(adj)
    key=[(pc[adj[v]],tuple(sorted(pc[adj[w]] for w in range(n) if adj[v]>>w&1)),
          sum(pc[adj[v]&adj[w]] for w in range(n) if adj[v]>>w&1)) for v in range(n)]
    classes=defaultdict(list)
    for v in range(n): classes[key[v]].append(v)
    groups=[classes[k] for k in sorted(classes)]
    best=None
    for perm in itertools.product(*[itertools.permutations(g) for g in groups]):
        order=[v for g in perm for v in g]
        code=0
        for i in range(n):
            ai=adj[order[i]]
            for j in range(i):
                code=code*2+(ai>>order[j]&1)
        if best is None or code<best: best=code
    return (tuple(sorted(key)),best)
level={(): [ [] ]}
graphs=[[]]   # 0 vertices
reps=[[0]]    # 1 vertex
for n in range(1,7):
    seen={}
    for adj in reps:
        for nb in range(1<<n):
            new=[a|((nb>>i&1)<<n) for i,a in enumerate(adj)]+[nb]
            c=canon(new)
            if c not in seen: seen[c]=new
    reps=list(seen.values())
    print(n+1,'vertices:',len(reps),flush=True)
assert len(reps)==1044
def mindeg2(adj): return all(pc[a]>=2 for a in adj)
sig={}
def addsig(t,adj):
    s=sum(pc[a] for a in adj)//2
    sig.setdefault((t,s),Counter())[V.signature(adj)]+=1
for adj in reps:
    s=sum(pc[a] for a in adj)//2
    if mindeg2(adj) and 9<=s<=12: addsig(7,adj)
cnt8=0
seen8=set()
for adj in reps:
    e7=sum(pc[a] for a in adj)//2
    for nb in range(1<<7):
        d=pc[nb]
        if d<2 or not 10<=e7+d<=16: continue
        new=[a|((nb>>i&1)<<7) for i,a in enumerate(adj)]+[nb]
        if not mindeg2(new): continue
        key=tuple(new)
        cnt8+=1
        addsig(8,new)
print('labelled 8-vertex candidates processed',cnt8,flush=True)
ok=True
for (t,s) in sorted(sig):
    mine=set(sig[t,s])
    theirs=set(V.signature(a) for a in V.graphs(t,s))
    print(t,s,'my signatures',len(mine),'astra signatures',len(theirs),'equal',mine==theirs,
          'only mine',len(mine-theirs),'only astra',len(theirs-mine))
    ok&=mine==theirs
    for N in (13,14):
        if t==7 or s>=24-N:
            for sg in mine: V.test9(N,t,s,sg)
print('ALL EQUAL' if ok else 'MISMATCH', '; test9 passes on all my signatures')
# count iso classes for t=7
c7=Counter()
for adj in reps:
    s=sum(pc[a] for a in adj)//2
    if mindeg2(adj): c7[s]+=1
print('7-vertex min-degree-2 classes by edges',sorted(c7.items()))
