# referee: explicit lambda=3 graphs (K_{m-1} + rank-3 high-girth contraction); all cores vs the knowledge sets at lambda=3
import sys, subprocess
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q4/ep2')
import excl as X, chain2, q4
from q4 import C,H4
def build(m,variant,same,total):
    k=m-2; N=H4(k)-1
    x=total//3; y=(total-x)//2; w=total-x-y
    L={(0,1):x,(2,3):x,(0,2):y,(1,3):y,(0,3):w,(1,2):w}
    nv=4; edges=[]
    for (a,b),l in L.items():
        prev=a
        for _ in range(l-1):
            edges.append((prev,nv)); prev=nv; nv+=1
        edges.append((prev,b))
    if nv>N+1: return None
    while nv<N+1:            # pendant path
        edges.append((nv-1,nv)); nv+=1
    z=0 if variant==0 else 4   # branch vertex or a subdivision vertex
    idx={v:i for i,v in enumerate(v for v in range(nv) if v!=z)}
    adj=[0]*N; att=[-1]*N; na=0
    for a,b in edges:
        if z in (a,b):
            o=b if a==z else a; att[idx[o]]=0 if same else na; na+=1
        else:
            adj[idx[a]]|=1<<idx[b]; adj[idx[b]]|=1<<idx[a]
    na=1 if same else na
    return N,m-1,na,adj,att
for m in map(int,sys.argv[1:]):
    q4.ok4m.clear(); q4.ok4m.update(x for x in X.CERT if x<m)
    kn=chain2.knowledge(m,-1,0)
    k=m-2; N=H4(k)-1; E3=C(m-1)+N+3
    for total in (k,k+1,k+2):
      for variant in (0,1):
        for same in (0,1):
            g=build(m,variant,same,total)
            if g is None: continue
            N_,c,na,adj,att=g
            inp='%d %d %d\n'%(N_,c,na)+''.join('%d %d\n'%(adj[i],att[i]) for i in range(N_))
            out=subprocess.run(['./cores'],input=inp,capture_output=True,text=True).stdout
            cs=[tuple(map(int,l.split())) for l in out.split('\n') if l]
            e=C(c)+sum(bin(a).count('1') for a in adj)//2+sum(1 for a in att if a>=0)
            free=not any(t==m for t,s in cs)
            if not free or e<E3:
                print('m=%d total=%d variant=%d same=%d: e=%d (E3=%d) m-core-free=%s -> not a test graph'%(m,total,variant,same,e,E3,free)); continue
            bad=[(t,s) for t,s in cs if t in kn and s not in kn[t]]
            print('m=%d total=%d variant=%d same=%d: e=%d=E(lambda=3), m-core-free, %d distinct (order,edges) of cores, %d with order in knowledge range, violations: %s'%(m,total,variant,same,e,len(cs),sum(1 for t,s in cs if t in kn),bad))
