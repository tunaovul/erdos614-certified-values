# self-contained re-proof of X(v,9) <= table for v = 9..25 with the referee's code only.
import subprocess,re,networkx as nx
src=open('stage1.py').read().split("for v,E in ((22,47)")[0]; exec(src)
from step1 import rd,oncyc,parts
ex7={n:n-1 for n in range(1,7)}
ex7.update(zip(range(7,21),[7,8,9,11,12,14,15,17,18,20,22,23,25,27]))   # all confirmed in girth.log
X={8:28}; target=dict(zip(range(9,26),[29,30,31,32,33,34,36,37,38,40,41,43,44,46,47,49,50])); used={}
for u in range(1,8): X[u]=C(u)
done={}
def none(u,E,m,c7,c8):
    k=(u,E,m,c7,c8)
    if k not in done:
        o=subprocess.run(['./gen',str(u),str(E),'cores',str(m),str(c7),str(c8),'thr','8'],capture_output=True,text=True).stdout
        done[k]='NONE' in o
    return done[k]
def K8(n,e):
    f=open('cc.txt','w'); c=0
    for g in rd(n):
        assert g.number_of_edges()==e
        for z in g:
            nb=list(g[z]); cl=[z]+list(range(n,n+7))
            for p in parts(len(nb)):
                H=[(a,b) for a,b in g.edges if z not in (a,b)]+[(cl[a],cl[b]) for a in range(8) for b in range(a)]+[(x,cl[q]) for x,q in zip(nb,p)]
                f.write('%d %d %s\n'%(n+7,len(H),' '.join('%d-%d'%t for t in H))); c+=1
    f.close(); o=subprocess.run('./core9 < cc.txt',shell=True,capture_output=True,text=True).stdout
    assert 'total %d with 9-core %d '%(c,c) in o,o; return c
for v in range(9,26):
    E=target[v]+1
    if v==9:   # any graph of min degree >= 2 on 9 vertices is a 9-core; else a vertex of degree <= 1
        X[9]=C(8)+1; assert X[9]==target[9]; continue
    assert E-1>X[v-1]
    need1=E-28
    if need1>ex7[v-7]: s1='count %d>%d'%(need1,ex7[v-7])
    else: assert need1==ex7[v-7]; s1='%d K8+G all have a 9-core'%K8(v-7,need1)
    assert E-21>ex7[v-6]
    surv=Counter(); needs={}
    for t in (8,7):
        u=v-t
        for s,co,cov in P[t]:
            if C(t)-s<=2*t-7: continue
            F=frozenset(9-i for i in co if 9-i>=3); al=False
            for l in range(u+1):
                b=E-s-l
                if b<0 or b>C(u): continue
                if 7 in cov:
                    if b<l or b>C(u)-C(l): continue
                    if 6 in cov and 2*l>u: continue
                bound=X[u] if not F else XF(F,u)
                if b>bound: needs[F,u]=min(needs.get((F,u),99),b); continue
                al=True
            if al: surv[t,s]+=1
    c8=max([s for t,s in surv if t==8],default=0); c7=max([s for t,s in surv if t==7],default=0); c7=max(c7,c8-2)
    for (F,u),b in needs.items():     # every condition-1 rejection re-proved by exhaustive generation
        if F: assert none(u,b,512+sum(1<<i for i in F),99,99),(F,u,b)
        else: assert b>X[u]
    assert none(v,E,512,c7,c8)
    X[v]=E-1
    print('X(%d,9) <= %d : step1 %s; step2 %d>%d; caps(7,8)=(%d,%d); class search NONE'%(v,E-1,s1,E-21,ex7[v-6],c7,c8),flush=True)
