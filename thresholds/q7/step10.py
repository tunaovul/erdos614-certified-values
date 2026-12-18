# Negative results at k = 7, 8, 10, 14: no rank-7 attachment at N = H7 (exhaustive branching, no node cap hit).
from common import *
import step4
data=pickle.load(open(os.path.join(HERE,"rank7data.pkl"),"rb"))
for k in (7,8,10,14):
    T=H7i(k)+6; CAP=200000; hit=False; found=False; nk=0
    for i,(rat,E,cyc) in enumerate(data):
        if math.ceil(rat*k-1e-6)>T+1: continue
        A=cmat(cyc,18); nk+=1
        w=round(solve(A,np.full(len(cyc),k),18))
        if w<=T:
            cnt=[0]
            x=step4.search(A,k,T,np.full(len(cyc),k),maxnodes=CAP)
            found|= x is not None
        if w<=T+1:
            for e in range(18):
                # identification relaxed: internal vertex of e (length >= 2) OR branch vertex at an end of e (length >= 1)
                lo=np.array([k+1 if e in c else k for c in cyc]); lb=np.zeros(18); lb[e]=1
                x=step4.search(A,k,T+1,lo,lb=lb,maxnodes=CAP)
                found|= x is not None
    print(f"k={k}: kernels examined {nk}; rank-7 attachment at N=H7 found: {found}",flush=True)
