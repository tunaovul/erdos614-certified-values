from cons import *
import itertools
out=[]
def add(tag,nv,E,L,idp,k,**kw):
    fn=f"g_{tag}.txt"; tot,ne,n,internal=dump(fn,nv,E,L,idp,k,**kw); out.append((fn,tot,ne,k))
for k in (7,8,9,10,11):
    L,idp=wagner(k)
    if idp is None:
        n,_,_=subdiv(8,WAG,L)
        for b in (range(n) if k<=9 else (0,n-1)): add(f"w{k}_b{b}",8,WAG,L,None,k,bridge_at=b)
    else:
        for z in range(L[idp]-1): add(f"w{k}_z{z}",8,WAG,L,idp,k,zpos=z)
add("k34_8_b0",7,K34,[2]*12,None,8,bridge_at=0); add("k34_8_b3",7,K34,[2]*12,None,8,bridge_at=3); add("k34_8_b7",7,K34,[2]*12,None,8,bridge_at=7)
add("k34_7_z",7,K34,[2]*12,0,7)
add("k34_7_z5",7,K34,[2]*12,5,7)
L,idp=petersen(9); 
for b in (0,5,10,15): add(f"p9_b{b}",10,PET,L,None,9,bridge_at=b)
add("p10_b0",10,PET,[1,1,3,3,3,3,3,3,1,1,3,3,1,1,2],None,10)
# k=6 witnesses
L6=[2,2,1,1,2,2,1,1,1,1,1,4]
n,edges,internal=subdiv(8,WAG,L6)
assert internal[11]==[12,13,14] and n==15
cl=[12]+list(range(15,21))
E1=edges+list(itertools.combinations(cl,2))
def wr(fn,tot,E,r):
    assert len(set(map(frozenset,E)))==len(E)
    open(fn,"w").write(f"{tot} {len(E)} {r}\n"+"".join(f"{a} {b}\n" for a,b in E))
wr("g_k6_q5.txt",21,E1,8); print("k6 Q5:",21,len(E1), "saving",len(E1)-C(7)-14)
# second: path 0,15,16,13 with new internal vertices; fresh labels for clique
cl2=[12]+list(range(17,23))
E2=edges+[(0,15),(15,16),(16,13)]+list(itertools.combinations(cl2,2))
wr("g_k6_q6.txt",23,E2,8); print("k6 Q6:",23,len(E2),"saving",len(E2)-C(7)-16)
for fn,tot,ne,k in out:
    N=tot-(k+1); print(fn,tot,ne,"N",N,"saving",ne-C(k+1)-N)
