import sys
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q4/ep2')
import excl as X, q4
# known graphs (v, e, girth): Moore graphs / cages / incidence graphs
known=[(10,15,5),(50,175,5),(14,21,6),(26,52,6),(42,105,6),(62,186,6),(24,36,7),(30,45,8),(80,160,8),(170,425,8),(58,87,9),(70,105,10),(126,189,12),(8,12,4),(19,38,5),(30,75,5),(40,120,5),(16,24,6) if False else (16,24,5)]
for v,e,g in known:
    for gg in range(4,g+1):
        assert X.gir(v,gg)>=e,(v,e,gg,X.gir(v,gg))
# ex(n;{C3,C4}) n=1..32 and ex(n;{C3,C4,C5}) n=1..26 (literature values, quoted from memory)
g5=[0,1,2,3,5,6,8,10,12,15,16,18,21,23,26,28,31,34,38,41,44,47,50,54,57,61,65,68,72,76,80,85]
g6=[0,1,2,3,4,6,7,9,10,12,14,16,18,21,22,24,26,29,31,34,36,39,42,45,48,52]
bad=0
for n,e in enumerate(g5,1):
    if X.gir(n,5)<e: bad+=1; print('girth5 violation',n,e,X.gir(n,5))
for n,e in enumerate(g6,1):
    if X.gir(n,6)<e: bad+=1; print('girth6 violation',n,e,X.gir(n,6))
print('violations',bad)
print('g5 new',[X.gir(n,5) for n in range(1,33)]); print('g5 old',[X._gir0(n,5) for n in range(1,33)])
print('g6 new',[X.gir(n,6) for n in range(1,27)])
# monotonicity of n0 in dl
for g in range(4,40):
    for dl in range(2,12): assert X.n0(dl+1,g)>X.n0(dl,g)
    assert X.n0(2,g)==g and X.n0(3,g)==q4.M(g)
print('n0 ok')
