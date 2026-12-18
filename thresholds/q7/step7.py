# Whole-graph brute force for small k: K_{k+1} plus the rank-7 attachment; count (k+2)-subsets of min degree >= 2.
from common import *
import subprocess, networkx as nx
from step4 import search
data=pickle.load(open(os.path.join(HERE,"rank7data.pkl"),"rb"))
def full(E,x,k,mode,e,bridge_to=0):
    G=nx.Graph(); nxt=12; paths=[]
    rep=list(range(12))          # zero-length kernel edges: merge their ends
    def find(a):
        while rep[a]!=a: a=rep[a]
        return a
    for (a,b),l in zip(E,x):
        if l==0: rep[find(a)]=find(b)
    for (a,b),l in zip(E,x):
        if l==0: paths.append(None); continue
        p=[find(a)]+[nxt+i for i in range(l-1)]+[find(b)]; nxt+=l-1; nx.add_path(G,p); paths.append(p)
    assert G.number_of_edges()==sum(x)
    bridge_to=find(bridge_to) if bridge_to<12 else bridge_to
    sub=sorted(G.nodes()); v=len(sub)
    if mode=="ident":
        z=paths[e][1]; others=[u for u in sub if u!=z]
        lab={z:0}; lab.update({u:k+1+i for i,u in enumerate(others)})
    else:
        lab={u:k+1+i for i,u in enumerate(sub)}
    edges=[(a,b) for a in range(k+1) for b in range(a+1,k+1)]+[(lab[a],lab[b]) for a,b in G.edges()]
    if mode=="bridge": edges.append((0,lab[bridge_to]))
    n=max(max(e_) for e_ in edges)+1; N=n-(k+1)
    assert len(edges)==(k+1)*k//2+N+7,(len(edges),N)
    return n,N,edges
def run(k,E,x,mode,e,tag,bridge_to=0):
    n,N,edges=full(E,x,k,mode,e,bridge_to)
    fn=os.path.join(HERE,f"g_{tag}.txt")
    open(fn,"w").write(f"{n} {len(edges)} {k+2}\n"+"\n".join(f"{a} {b}" for a,b in edges)+"\n")
    out=subprocess.run([os.path.join(HERE,"brute"),fn],capture_output=True,text=True).stdout.strip()
    print(f"k={k} {mode} N={N} (H7={H7i(k)}) lengths={list(map(int,x))} :: {os.path.basename(out)}",flush=True)
    # control: the same graph does contain cores of order k and k+3 or so (test is not vacuous)
if __name__=="__main__":
    ks=[int(a) for a in sys.argv[1:]]
    E,w,rows=pickle.load(open(os.path.join(HERE,"rows.pkl"),"rb"))
    rat,E0,cyc=data[0]; A=cmat(cyc,18); assert tuple(E0)==tuple(E)
    for k in ks:
        T=H7i(k)+6
        for extra in (0,1):
            x=search(A,k,T+extra,np.full(len(cyc),k))
            if x is not None:
                run(k,E,x,"bridge",None,f"k{k}_bridge_v0",0); run(k,E,x,"bridge",None,f"k{k}_bridge_v5",5)
            done_i=False
            for e in range(18):
                lo=np.array([k+1 if e in c else k for c in cyc]); lb=np.zeros(18); lb[e]=2
                xi=search(A,k,T+extra+1,lo,lb=lb)
                if xi is not None: run(k,E,xi,"ident",e,f"k{k}_ident_e{e}"); done_i=True; break
            if (x is not None) or done_i: break
