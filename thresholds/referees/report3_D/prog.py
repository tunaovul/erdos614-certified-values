from cons import *
cw=cycles(8,WAG); cp=cycles(10,PET)
ok=True
for k0 in (7,9,10,11,12,14):
    L,idp=wagner(k0)
    for c in cw:
        h=sum(L[i] for i in c)-k0; d=sum(1 if i<8 else 2 for i in c)-6
        good = h>=0 and h!=2 and d>=0 and (d==0 or h+d>2) and (idp is None or idp not in c or h>=1)
        ok&=good
        if not good: print("W fail",k0,sorted(c),h,d)
    # H5 increments by 16 per 6
    assert all(H5(k0+6*a)==H5(k0)+16*a for a in range(50))
for k0 in range(23,28):
    L,idp=petersen(k0); assert idp is None
    L2,_=petersen(k0+5); assert all(b==a+1 for a,b in zip(L,L2))
    for c in cp:
        h=sum(L[i] for i in c)-k0; d=len(c)-5
        good = h>=0 and h!=2 and d>=0 and (d==0 or h+d>2)
        ok&=good
        if not good: print("P fail",k0,sorted(c),h,d)
print("progression conditions:",ok)
# does continuing the k=8 row to 14 create a 16-cycle (report's remark)?
L=[int(c)+1 for c in "22112211"]+[int(c)+2 for c in "2225"]
print("k=8 row continued to 14: cycle lengths",sorted(set(sum(L[i] for i in c) for c in cw)))
# bound comparisons used in sec 3/4
import math
for g in range(7,2000):
    assert -(-11*g//4) >= H5(g)+4
    assert H5(g) > H4(g)+1
    if g>=12: assert H6(g) > H5(g)+1
    if g>=12: assert math.ceil(54*g/17)-6 > H6(g)+1
print("min g with H6>H5+1:",min(g for g in range(7,100) if H6(g)>H5(g)+1), [g for g in range(7,30) if not H6(g)>H5(g)+1])
print("min g with r7>H6+1:",[g for g in range(7,30) if not -(-54*g//17)-6>H6(g)+1])
