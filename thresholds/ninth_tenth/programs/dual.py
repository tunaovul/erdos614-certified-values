exec(open("thresholds/ninth_tenth/programs/z.py").read().split("if __name__=='__main__':")[0].replace('split("if __name__")[0]', 'split("if __name__")[0]'))
from fractions import Fraction as F
B=[[F(i in c) for c in A]+[F(1)]+[F(i==j) for j in range(27)] for i in range(27)]
P=[]
for j in range(36):
    k=len(P)
    a=next((i for i in range(k,len(B)) if B[i][j]),None)
    if a is None: continue
    r=[x/B[a][j] for x in B[a]]
    B[k],B[a]=B[a],B[k]
    B=[r if i==k else [x-v[j]*y for x,y in zip(v,r)] for i,v in enumerate(B)]
    P.append(j)
T=[i for i in range(36) if i not in P]
if __name__=='__main__':
    print(T)
    for j,r in zip(P,B):print(j,r[36],*[-r[x] for x in T])
