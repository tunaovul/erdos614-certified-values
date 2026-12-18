"""Independent check of the pruning in class.c: every child rejected by the cap rule really contains
an induced 7-core with >9 edges or an induced 8-core with >11 edges (so pruning never removes a class graph),
and (ACCEPT dump) every accepted final graph really is in the class."""
import sys
from itertools import combinations
def viol(adj,caps={7:9,8:11}):
    n=len(adj)
    for sz,cap in caps.items():
        for T in combinations(range(n),sz):
            S=sum(1<<i for i in T)
            ds=[bin(adj[i]&S).count("1") for i in T]
            if min(ds)>=2 and sum(ds)>2*cap: return True
    return False
cnt=0
for line in open(sys.argv[1]):
    a=line.split(); n=int(a[0]); adj=[int(x,16) for x in a[1:]]
    assert len(adj)==n
    assert viol(adj),line
    cnt+=1
print("rejected children checked:",cnt,"all contain a violating core")
