import importlib.util
import os; HERE=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("av",HERE+"/../../verify2.py")
av=importlib.util.module_from_spec(spec); spec.loader.exec_module(av)
# known extremal numbers (from memory; used only as a sanity comparison): ex(v;{C3,C4}) v=1..24
g5=[0,1,2,3,5,6,8,10,12,15,16,18,21,23,26,28,31,34,38,41,44,47,50,54]
# ex(v;{C3,C4,C5}) v=1..20
g6=[0,1,2,3,4,6,7,9,10,12,14,16,18,21,22,24,26,29,31,34]
bad=0
for v,x in enumerate(g5,1):
    if av.gir(v,5)<x: print("gir too small",v,5,av.gir(v,5),x); bad+=1
for v,x in enumerate(g6,1):
    if av.gir(v,6)<x: print("gir too small",v,6,av.gir(v,6),x); bad+=1
# cages: (3,g)-cage orders give cubic graphs with e=3v/2
for g,v in [(5,10),(6,14),(7,24),(8,30),(9,58),(10,70),(11,112),(12,126)]:
    if av.gir(v,g)<3*v//2: print("cage violation",g,v,av.gir(v,g)); bad+=1
    assert av.M(g)<=v,(g,v,av.M(g))
# every table cell must be <= P bound computed without reading that cell: check P monotone sanity only
for (n,r),x in av.exact.items():
    assert av.P(n,r,3)>=x and av.P(n,r,2)>=x,(n,r)
print("gir sanity: violations",bad, "gir(v,5) v=5..16:",[av.gir(v,5) for v in range(5,17)])
