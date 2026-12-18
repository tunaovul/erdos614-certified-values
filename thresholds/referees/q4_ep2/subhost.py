# referee: induced subgraphs of an explicit lambda=3 graph are existing hosts; excl (with the lambda=3 knowledge sets) must not exclude them
import sys, subprocess, random
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q4/ep2')
import excl as X, chain2, q4
from q4 import C,H4
from extremal_build import build
random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1)
m=int(sys.argv[1]); k=m-2
q4.ok4m.clear(); q4.ok4m.update(x for x in X.CERT if x<m)
kn=chain2.knowledge(m,-1,0)
N,c,na,adjU,att=build(m,1,1,k+1)
n=N+c; adj=[0]*n
for i in range(c):
    for j in range(c):
        if i!=j: adj[i]|=1<<j
for i in range(N):
    for j in range(N):
        if adjU[i]>>j&1: adj[c+i]|=1<<(c+j)
    if att[i]>=0: adj[c+i]|=1<<att[i]; adj[att[i]]|=1<<(c+i)
hosts=[]
for _ in range(int(sys.argv[3]) if len(sys.argv)>3 else 200):
    v=random.randint(6,20)
    # bias: some clique vertices, some outside
    A=random.sample(range(n),v)
    sub=[sum(1<<A.index(w) for w in A if adj[u]>>w&1) for u in A]
    e=sum(bin(a).count('1') for a in sub)//2
    hosts.append((v,e,sub))
inp=''.join('%d\n%s\n'%(v,' '.join(map(str,sub))) for v,e,sub in hosts)
out=subprocess.run(['./orders'],input=inp,capture_output=True,text=True).stdout.split()
wrong=0; runs=0; dens=[]
for (v,e,sub),om in zip(hosts,out):
    om=int(om); absent=[r for r in range(3,m) if not om>>r&1]
    assert not om>>m&1
    dens.append(e)
    for trial in range(6):
        F=frozenset([m]+(absent if trial==0 else random.sample(absent,random.randint(0,len(absent)))))
        for useK in (0,1):
            X.MEMO.clear(); X.ALLOWED.clear()
            if useK: X.ALLOWED.update(kn)
            runs+=1
            if X.excl(v,e,m,F): wrong+=1; print('WRONG',m,v,e,sorted(F),useK)
X.ALLOWED.clear()
print('m=%d: %d induced hosts (edges %d..%d), %d excl runs, wrong exclusions %d'%(m,len(hosts),min(dens),max(dens),runs,wrong))
