# Exact certificates for the real rank-7 bounds: an integer multiset of cycles with every kernel edge used at most
# cap times.  Then cap*W >= (number of cycles)*g for every length assignment with girth >= g (real or integer).
# Kernel 0: 20 cycles at cap 6 (ratio 10/3).  Every other kernel: at least 81 cycles at cap 24 (ratio >= 27/8).
# The multisets are found by MILP but verified here in exact integer arithmetic.
from common import *
data=pickle.load(open(os.path.join(HERE,"rank7data.pkl"),"rb"))
def pack(cyc,cap):
    A=cmat(cyc,18).T
    r=milp(-np.ones(len(cyc)),constraints=LinearConstraint(A,-np.inf,cap),integrality=np.ones(len(cyc)),bounds=Bounds(0,np.inf))
    assert r.status==0
    y=[int(round(t)) for t in r.x]
    load=[0]*18
    for yc,c in zip(y,cyc):
        assert yc>=0
        for e in c: load[e]+=yc
    assert max(load)<=cap          # exact check
    return sum(y),y
n0,y0=pack(data[0][2],6); print("kernel 0: cycles packed at capacity 6:",n0, "=> W >= ",n0,"/6 g")
assert n0==20
worst=10**9; certs=[(n0,6)]
for i in range(1,len(data)):
    n,y=pack(data[i][2],24); worst=min(worst,n); certs.append((n,24))
    assert n>=81,(i,n)
print("all other 2591 kernels: at least",worst,"cycles at capacity 24 => W >= 27g/8")
pickle.dump(certs,open(os.path.join(HERE,"packing_counts.pkl"),"wb"))
