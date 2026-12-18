"""gstage1.py v E : stage 1 at a general cell.  Hypothesis: H has v vertices, exactly E edges, no 9-core, min degree >= 2.
For every graph S on t = 8, 7 vertices with min degree >= 2 and p = C(t)-e(S) > 2t-7 ("sparse") and every l,
apply conditions 1-3 of ../x21_9/PROOF.md section 2.2 (condition 1 in exact form: b <= X_F(u), F = {9-i : i a core order of S}) with u = v - t, b = E - s - l.
Prints the largest surviving s for t = 8 (c8) and t = 7 (c7) and the resulting caps for the class search:
CAP8 = c8 (valid when H has no 8-core with >= 19 edges), CAP7 = max(c7, c8 - 2) (valid when also no closed 7-core has >= 14 edges)."""
import sys
import av2
from av2 import C,P,impossible,exact
from stage1_lib import profile,decode,pc
from collections import Counter
exact[20,9]=43; av2.P.cache_clear(); av2.gir.cache_clear()
_xf={}
def XF(F,u):
    """exact maximum number of edges on u vertices with no core of order in F or 9 (xf.py chains; F empty: X(u,9), u<=18)."""
    assert F<=frozenset({3,4,5,6}) and u<=19
    if not F: return P(u,9,3)
    key="".join(str(i) for i in sorted(F))
    if key not in _xf: _xf[key]=list(map(int,open("xf/F%s.txt"%key).read().split())); assert len(_xf[key])>=19
    return _xf[key][u-1]
def run(v,E,verbose=True):
    graphs={7:[],8:[]}
    for line in open("all8.txt"):
        a=line.split(); n=int(a[0])
        if n in graphs: graphs[n].append(decode(n,[int(x,16) for x in a[1:]]))
    assert len(graphs[7])==1044 and len(graphs[8])==12346
    surv=Counter(); detail={}
    for t in (8,7):
        u=v-t; allp=C(t+1)
        for adj in graphs[t]:
            if min(pc[x] for x in adj)<2: continue
            s=sum(pc[x] for x in adj)//2; p=C(t)-s
            if p<=2*t-7: continue
            I,cov=profile(adj)
            c6=len(cov[6])==allp; c7=(t==7) or len(cov[7])==allp
            alive=[]
            for l in range(u+1):
                b=E-s-l
                if b<0 or b>C(u): continue
                if b>XF(frozenset(9-i for i in I if 9-i>=3),u): continue
                if c7 and (b<l or b>C(u)-C(l)): continue
                if c6 and c7 and 2*l>u: continue
                alive.append(l)
            if alive: surv[t,s]+=1; detail.setdefault((t,s),(sorted(I),c6,c7,alive[0],alive[-1]))
    c8=max([s for t,s in surv if t==8],default=0); c7=max([s for t,s in surv if t==7],default=0)
    if verbose:
        print("cell v=%d E=%d: surviving (t,s):count"%(v,E),sorted(surv.items()))
        print("  c8=%d c7=%d -> CAP8=%d CAP7=%d"%(c8,c7,c8,max(c7,c8-2)))
    return c8,max(c7,c8-2)
if __name__=="__main__":
    run(int(sys.argv[1]),int(sys.argv[2]))
