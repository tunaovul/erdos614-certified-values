from math import comb
from fractions import Fraction as Fr
# claimed bounds: r<=r1: must be <= floor(N^2/4) (Lemma A needs e>N^2/4 => core); r>r1 (r<=N<=2r-4): IH1; N=2r-3: C(r,2)
bad=0
for line in open('sa_out.txt'):
    p=line.split(); N,R,b=map(int,p[:3]); r1=(N+3)//2
    if R<=r1:
        bound=N*N//4; kind='N^2/4'
        if R>=5: avg=comb(N,2)*Fr(R*(R-1),(2*R-3)*(2*R-4)); bound=min(bound,int(avg)); kind='min(N^2/4,avg)'
        if N==2*R-3: bound=min(bound,comb(R,2)); kind+='/BDRY'
    else: bound=comb(R-1,2)+N-R+1; kind='IH1'
    flag='' if b<=bound else '  <<<<< EXCEEDS'
    if b>bound: bad+=1
    print(N,R,'found',b,'bound',bound,kind,'tight' if b==bound else '',flag)
print('exceed count',bad)
