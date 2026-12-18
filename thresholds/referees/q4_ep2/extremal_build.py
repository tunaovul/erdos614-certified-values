import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+"/../../q4"); from q4 import C,H4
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
