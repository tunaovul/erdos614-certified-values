# Parity certificate on kernel 0 for odd residues: three tight cycles C1,C2,C3 with C1+C2+C3 = 2*(edge set)
# have even total length, so for odd g their total is >= 3g+1.  LP with these extra rows (d free).
from common import *
import itertools
from scipy.optimize import linprog
E,w,cyc,tight=pickle.load(open(os.path.join(HERE,"heawood_kernel.pkl"),"rb"))
At=cmat(tight,18)
tri=[]
for a,b,c in itertools.combinations(range(len(tight)),3):
    s=At[a]+At[b]+At[c]
    if (s%2==0).all(): tri.append((a,b,c))
print("tight cycles:",len(tight),"even triples:",len(tri))
for r in (1,3,5):
    rows=[At]+[ (At[a]+At[b]+At[c]).reshape(1,-1) for a,b,c in tri]
    rhs=[r]*len(tight)+[3*r+1]*len(tri)
    A=np.vstack(rows)
    res=linprog(np.ones(18),A_ub=-A,b_ub=-np.array(rhs,float),bounds=[(None,None)]*18,method="highs")
    T=(10*r+2)//3+1
    print(f"r={r}: LP with parity rows = {res.fun:.6f}; ceil = {math.ceil(res.fun-1e-9)}; target {T}")
    # exact dual certificate: rationalise duals
    from fractions import Fraction
    y=[Fraction(-m).limit_denominator(1000) for m in res.ineqlin.marginals]
    assert all(v>=0 for v in y)
    load=[sum(y[i]*int(A[i,e]) for i in range(len(y))) for e in range(18)]
    val=sum(y[i]*rhs[i] for i in range(len(y)))
    print("   exact dual: all edge loads equal 1:",all(l==1 for l in load),"dual value",val,"=> sum d >=",val, "=> integer bound",math.ceil(val))
