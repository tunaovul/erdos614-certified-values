# independent exact check of every numeric side condition of PROOF_ALL_K.md, Sections 7-9
import sys
from math import comb
from fractions import Fraction as Fr
def ceil_fr(x): return -((-x.numerator)//x.denominator)
def hA(N,e):  # Lemma A's h for integer e
    r1=(N+3)//2; h=r1
    for r in range(r1+1,N+1):
        if e>comb(r-1,2)+N-r+1: h=r
        else: break
    return r1,h
def check(m,full):
    errs=[]
    C=comb(m-1,2)
    def A(cond,msg):
        if not cond: errs.append((m,msg))
    half=-(-(m+1)//2)  # ceil((m+1)/2)
    # --- BAND
    for t in range(1,m-3):
        N=t+1
        # setup: S exists
        if t<=m-5: A(C+1>comb(m-2,2)+t+1,'setup band')
        else: A(C+1>comb(m-2,2)+m-2,'setup bdry')
        # case 1: j range
        A(2<=N<=m-3 and m-N>=3,'case1 r range')
        # case 2
        for q in (range(3,N+1) if full else sorted(set([3,min(N,(m-3)//2),min(N,(m-3)//2+1),N,(N+3)//2]))):
            if q<3 or q>N: continue
            if 2*q<=m-3:
                r=m-q; A(4<=r<m and r<=m-1<=2*r-4,'2a IH1 range')
                # e(H) <= C(r-1,2)+q + C(q,2)+N-q + N ; need < C+t+2
                A(comb(r-1,2)+q+comb(q,2)+N-q+N < C+t+2,'2a final')
            else:
                r=m-q; A(3<=r and m-1>=2*r-3 and r<m,'2b r range'); A(m-1>=6,'C4')
        # case 2b (depends on N only)
        eS_max=(m-1)**2//4
        eU_min=C+t+2-eS_max-(t+1)
        if eU_min<=comb(N,2) and N>=3:
            A(4*eU_min>N*N,'2b dense'); A(N>=7 and N<m,'2b N>=7'); A(2*N>=m+1,'2b N>=(m+1)/2')
            r1,h=hA(N,eU_min); A(h>=half,'2b h'); 
            for hh in range(half,h+1):   # proof may use any h' in [half,h]; l=m-1-h'
                pass
            l=m-1-h; A(l>=0 and 2*l<=m-3,'2b l'); A(m-1>=6,'C(a) M')
            # qS=0
            A(C+t+2-comb(N,2)-N > m-1,'2b qS=0')
            for qS in (range(3,l+1) if full else sorted(set([3,l]))):
                if qS<3 or qS>l: continue
                A(m-1-qS>=5,'2b M-q>=5'); eS=comb(qS,2)+m-qS; j=m-qS
                A(j>=h+1,'j*>=h+1')
                if j<=N:
                    A(4<=j<m and j<=N<=2*j-4,'2b IH1 range')
                    A(eS+comb(j-1,2)+N-j+1+N < C+t+2,'2b final a')
                else:
                    A(eS+comb(N,2)+N < C+t+2,'2b final b')
    # --- BDRY
    A(m>=9,'9prime')
    A(C+m-(m-1) > comb(m-1,2),'bdry setup')  # edges of H-x-y >= C+1 > BDRY(m-1)=C(m-2,2)+m-2
    A(comb(m-2,2)+m-2==C,'identity')
    # Lemma 9' brute: is there a degree sequence contradiction? (hand-checked; here only the inequalities)
    twoe=2*(C+m)
    a=(m-1)//2; A(2*a+(2*m-4)*(m-a)>twoe,"9' small a")
    if m%2: A((2*m-3)*(m+1)//2>twoe,"9' odd")
    else:
        i=ceil_fr(Fr((2*m-3)*m,2)+(2*m-3)-twoe); A(i*m//2>C+m,"9' even")
    # Case D
    N=m-1; eS_min=(m-1)**2//4+1; r1,h=hA(N,eS_min); A(r1==(m+2)//2 and h>=r1 and N>=7,'D h')
    for hS in range(r1,N+1):   # h_S can be anything >= r1 depending on e_S
        l=m-1-hS; M=m-2
        if l<0: continue
        A(2*l<=M-1,'D l'); A(M>=6,'D M')
        A(m//2<=m-3,'D arc')
        for q in (range(3,l+1) if full else sorted(set([3,l]))):
            if q<3 or q>l: continue
            A(M-q>=5,'D M-q'); r=m-q; A(4<=r<m and r<=m-1<=2*r-4,'D IH1')
            A(comb(q,2)+m-1-q+comb(r-1,2)+q+m-2 < C+m,'D final')
    # Case Sp
    N=m-2; eU_min=C+m-(m-1)**2//4-(m-2); A(4*eU_min>N*N and N>=7,'Sp dense')
    r1,h0=hA(N,eU_min); A(h0>=half,'Sp h')
    A(C+m-comb(m-2,2)-(m-2) > m-1,'Sp qS=0')
    for h in range(half,N+1):
        l=m-1-h; A(2*l<=m-3,'Sp l')
        for qS in (range(3,l+1) if full else sorted(set([3,l]))):
            if qS<3 or qS>l: continue
            A(m-1-qS>=5,'Sp M-q'); j=m-qS; A(4<=j<m and j<=N<=2*j-4,'Sp IH1')
            A(comb(qS,2)+m-qS+comb(j-1,2)+N-j+1+m-2 < C+m,'Sp final')
    return errs
lo,hi,fullto=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
tot=0
for m in range(lo,hi+1):
    e=check(m,m<=fullto)
    if e:
        tot+=len(e); print(m,sorted(set(x[1] for x in e)))
print('checked m in [%d,%d], full q-loops up to %d, failures: %d'%(lo,hi,fullto,tot))
