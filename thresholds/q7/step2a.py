# (a) minimum order of rank 7 and girth >= g over all 2592 cubic kernels (nonnegative integer lengths)
# (b) designated relaxed minimum: some kernel edge e has all cycles through it >= g+1
# kernels pruned by LP ratio: integer minimum >= ceil(ratio*g).
from common import *
GMAX=int(sys.argv[1]) if len(sys.argv)>1 else 66
data=pickle.load(open(os.path.join(HERE,"rank7data.pkl"),"rb"))
mats=[cmat(cyc,18) for _,_,cyc in data]
bad=0
for g in range(7,GMAX+1):
    T=H7i(g)+6
    cand=[i for i,(rat,E,cyc) in enumerate(data) if math.ceil(rat*g-1e-6)<=T+1]
    best=10**9; ties=[]; bestd=10**9
    for i in cand:
        rat,E,cyc=data[i]; A=mats[i]
        w=round(solve(A,np.full(len(cyc),g),18))
        if w<best: best=w; ties=[i]
        elif w==best: ties.append(i)
        if w<=T+1:
            for e in range(18):
                rhs=np.array([g+1 if e in c else g for c in cyc],float)
                wd=round(solve(A,rhs,18)); bestd=min(bestd,wd)
    ok = best==T and bestd>=T+1
    bad+= not ok
    print(f"g={g} H7={H7i(g)} candidates={len(cand)} minorder={best-6} extremal kernels={ties} designated min order={bestd-6}", "OK" if ok else "MISMATCH",flush=True)
print("mismatches:",bad)
