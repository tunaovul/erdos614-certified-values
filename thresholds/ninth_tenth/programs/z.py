E=[(0,1),(0,2),(0,3),(1,4),(1,5),(2,6),(2,7),(3,8),(3,9),(4,10),(4,11),(5,12),(5,13),(6,10),(6,12),(7,14),(7,15),(8,11),(8,13),(9,16),(9,17),(10,16),(11,14),(12,17),(13,15),(14,17),(15,16)]
V=[2,1,1,2,2,2,1,2,1,1,1,1,1,2,2,2,2,2,2,2,2,1,1,1,1,2,2]
exec(open("thresholds/ninth_tenth/programs/ten.py").read().split("if __name__")[0])
C=circuits(E)
A=[c for c in C if sum(V[i] for i in c)==10]
from collections import Counter
def parities():
    # cycle basis projection on non-tree edges
    nodes={0}
    tree=set()
    for i,(x,y) in enumerate(E):
        if x in nodes and y not in nodes:tree.add(i);nodes.add(y)
    assert len(tree)==17
    cords=[i for i in range(len(E)) if i not in tree]
    masks=[sum(1<<j for j,i in enumerate(cords) if i in c) for c in A]
    return [tuple((m&w).bit_count()%2 for m in masks) for w in range(1024)]
if __name__=='__main__':
    print(Counter(len(c) for c in A),Counter(map(sum,parities())))
    for i,(x,y) in enumerate(E):print(i,x,y,V[i],Counter(len(c) for c in A if i in c))
    for i,c in enumerate(A):print(i,c)
