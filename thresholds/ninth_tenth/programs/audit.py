# Small arithmetic and endpoint audits. Prints upper or lower checks by section.
from math import log2,ceil,floor,comb,sqrt
L=log2
for x,a,y in [(.24,.18,.20),(.20,.25,.14),(.14,.36,.09),(.09,.48,.067),(.067,.54,.06)]:
    t=1-a
    lower=3*t*t/8-2.75*t/450
    upper=450**-2+(405000**(1/(225*a-1.5))-1)/2
    print('B',x,a,y,lower,upper)
    assert lower>x and upper<y
print('B rho',(405000**(1/floor(.415*450))-1)/2)
for m in [450,700]:
    for c in (2,1.35):
        T=3*c*L(2*m*m)+3
        print('C',m,c,(13*m+(1.62*T)**2/2)/m**2)
m=55000
l=sqrt(m/50)
print('D',100*l+700+(2.42*l+2)*(8*(2.12*l+6)+5)+1)
for m,p in [(450,5),(624,6),(4*7**3,7)]:
    v=m
    print("F",m,p,comb(12,4)*(2*p)**4/v**3,4*p*(4*p+1)+2*p)
for m,l,d,h in [(17000,30,76,82),(18500,33,83,90)]:
    total=16*l+1400+11*(8*d+4)+1.01*h/.034+2*h+sum(4*d+4+12*(l+l//(a-1)+4) for a in (2,2,3,4,6,10))
    print('H',m,total,.054*m*m/1001-m/2-16*l-110)
    assert total<m
for m,u in [(4650,26),(4796,26),(5701,27)]:
    print('Q',m,2**(u/((m-3)//2)),13/m+(1.62*(6*u+3))**2/(2*m*m))
    assert 2**(u/((m-3)//2))<1.0078-10/(m*m)
for row in open('thresholds/ninth_tenth/programs/short.out').read().splitlines()[1:]:
    m,n,*_=map(int,row.split())
    assert n<=m*m//4
print('short checks passed')
print("T",3336+108+ceil(.260*1727)+755,755+6*530+ceil(.260*1727)+72+108)
assert 3336+108+ceil(.260*1727)+755==4649
m=4627
assert 2**26*10000**2312<10079**2312
assert 13/m+(1.62*159)**2/(2*m*m)<.0044
assert (.166-.0631-164/1683-3/m-.0044)>.0003
assert 16*(.0631*m*m-2)>1.008*m*m
assert m*m/(.0631*m*m-16)<16
print("U",2**(26/2312),13/m+(1.62*159)**2/(2*m*m),.166-.0631-164/1683-3/m-.0044,746+3336+108+ceil(.2588*1683))
