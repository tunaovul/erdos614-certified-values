import sys,time
from cons import *
KMAX=int(sys.argv[1])
bad=[]
for k in range(9,KMAX+1):
    if k in (10,14): continue
    mode,e,x=lengths(k)
    adj,paths=subdivision(x)
    if mode=="bridge": wheres=sorted(adj)          # every vertex of the subdivision
    else: wheres=list(range(1,x[e]))               # every internal vertex of the marked path
    tot=0; res=set()
    for wv in wheres:
        G,N=whole(k,x,mode,e,wv); assert N==H7(k),(k,N,H7(k))
        cc=core_counts(G,k,k+3); tot+=1
        res.add((cc[k],cc[k+1],cc[k+2],cc[k+3]))
        if cc[k+2]!=0: bad.append((k,wv))
    print(f"k={k} {mode} W={sum(x)} N={N}=H7 n={len(G)} edges=C({k+1},2)+N+7: attachments tested {tot}; (#cores of order k,k+1,k+2,k+3) seen: {sorted(res)}",flush=True)
print("bad:",bad)
