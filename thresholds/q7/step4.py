# Constructions.  Part A: for k = 7..KS, least N reachable by bridge / identification over all near-extremal kernels
# (girth >= k, no (k+2)-cycle; identification: internal vertex of a path of length >= 2, cycles through it >= k+1).
# Part B: progression rows on kernel 0 (Heawood minus an edge): base k0 per residue mod 6, increment w per +6.
from common import *
sys.setrecursionlimit(10000)
data=pickle.load(open(os.path.join(HERE,"rank7data.pkl"),"rb"))
def search(A,k,target,lo,forb0=None,lb=None,maxnodes=4000):
    """find nonneg integer x, sum x = target... (<= target), A x >= lo, no cycle of length k+2. lazy branching."""
    nc=A.shape[0]; nodes=[0]
    def rec(lo,up):
        nodes[0]+=1
        if nodes[0]>maxnodes: raise RuntimeError("node cap hit")
        cons=[LinearConstraint(A,lo,up),LinearConstraint(np.ones((1,18)),-np.inf,target)]
        r=milp(np.ones(18),constraints=cons,integrality=np.ones(18),bounds=Bounds(np.zeros(18) if lb is None else lb,np.inf))
        if r.status!=0: return None
        x=np.round(r.x).astype(int); L=A@x
        badc=np.where(L==k+2)[0]
        if len(badc)==0: return x
        c=badc[0]
        lo2=lo.copy(); lo2[c]=k+3
        s=rec(lo2,up)
        if s is not None: return s
        if lo[c]<=k+1:
            up2=up.copy(); up2[c]=k+1
            return rec(lo,up2)
        return None
    return rec(lo.astype(float),np.full(nc,np.inf))
def partA(KS):
    res={}
    for k in range(7,KS+1):
        T=H7i(k)+6; found=None
        for extra in (0,1,2):
            cands=[i for i,(rat,E,cyc) in enumerate(data) if math.ceil(rat*k-1e-6)<=T+extra+1]
            hits=[]
            for i in cands:
                rat,E,cyc=data[i]; A=cmat(cyc,18)
                x=search(A,k,T+extra,np.full(len(cyc),k))
                if x is not None: hits.append(("bridge",i,None,x))
                for e in range(18):
                    lo=np.array([k+1 if e in c else k for c in cyc]); lb=np.zeros(18); lb[e]=2
                    x=search(A,k,T+extra+1,lo,lb=lb)
                    if x is not None: hits.append(("ident",i,e,x)); break
            if hits: found=(extra,hits); break
        extra,hits=found
        kinds=sorted(set((h[0],h[1]) for h in hits))
        print(f"k={k}: H7={H7i(k)} least N by rank-7 attachment = H7+{extra} = {H7i(k)+extra}; realised by {kinds}",flush=True)
        res[k]=(extra,hits)
    pickle.dump(res,open(os.path.join(HERE,"partA.pkl"),"wb"))
def partB():
    E,w,cyc,tight=pickle.load(open(os.path.join(HERE,"heawood_kernel.pkl"),"rb"))
    A=cmat(cyc,18); wc=(A@w).astype(int)
    rows={}
    for r in range(6):
        k=6+r if r>=1 else 12
        while True:
            T=H7i(k)+6
            # progression constraints: w=6: h>=0 (h!=2 by search); w=8: h>=1; others h>=0
            lo=np.array([k+1 if wc[j]==8 else k for j in range(len(cyc))])
            x=search(A,k,T,lo)
            if x is not None: rows[r]=(k,"bridge",None,x); break
            hit=None
            for e in range(18):
                lo2=np.array([max(lo[j],k+1) if e in cyc[j] else lo[j] for j in range(len(cyc))]); lb=np.zeros(18); lb[e]=2
                x=search(A,k,T+1,lo2,lb=lb)
                if x is not None: hit=(k,"ident",e,x); break
            if hit: rows[r]=hit; break
            k+=6
        print("residue",r,"base k0",rows[r][0],rows[r][1],"edge",rows[r][2],"lengths",list(map(int,rows[r][3])),"W",int(rows[r][3].sum()),flush=True)
    pickle.dump((E,w,rows),open(os.path.join(HERE,"rows.pkl"),"wb"))
if __name__=="__main__":
    if sys.argv[1]=="A": partA(int(sys.argv[2]))
    else: partB()
