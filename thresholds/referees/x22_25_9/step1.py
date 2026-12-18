import sys, networkx as nx
from networkx.algorithms.graph_hashing import weisfeiler_lehman_graph_hash as wl
from networkx.algorithms.isomorphism import GraphMatcher
import os; HERE=os.path.dirname(os.path.abspath(__file__))
A=HERE+'/../../x22_25_9/'
def rd(n):
    L=[]
    for l in open('g7_%d.txt'%n):
        a=l.split(); g=nx.empty_graph(n); g.add_edges_from(tuple(map(int,x.split('-'))) for x in a[2:]); L.append(g)
    return L
def author(n,e):
    L=[]
    for l in open(A+'girth%d.log'%n):
        if l.startswith('FINAL'):
            a=l.split()
            if int(a[1])!=e: continue
            g=nx.empty_graph(n); w=[int(x,16) for x in a[2:]]
            g.add_edges_from((i,j) for i in range(n) for j in range(i) if w[i]>>j&1); assert g.number_of_edges()==e; L.append(g)
    return L
def oncyc(g,z,L):
    def f(x,s,d): return g.has_edge(x,z) if d==L else any(f(y,s|{y},d+1) for y in g[x] if y not in s)
    return f(z,{z},1)
def parts(k):
    if k==0: yield []; return
    for p in parts(k-1):
        for b in range(max(p,default=-1)+2): yield p+[b]
EX={16:20,17:22,18:23} if __name__=="__main__" else {}
for n,e in EX.items():
    mine=rd(n); au=author(n,e)
    for g in mine: assert g.number_of_edges()==e and nx.girth(g)>=7
    B={}
    for i,g in enumerate(mine): B.setdefault(wl(g),[]).append(i)
    hit=set()
    for g in au:
        m=[i for i in B.get(wl(g),[]) if nx.is_isomorphic(g,mine[i])]; assert len(m)==1; hit.add(m[0])
    off=[(i,[z for z in g if not oncyc(g,z,7)]) for i,g in enumerate(mine)]; off=[x for x in off if x[1]]
    print(n,e,'my classes',len(mine),'author labelled',len(au),'classes hit',len(hit),'| classes with a vertex on no 7-cycle:',len(off), 'sum of such z',sum(len(x[1]) for x in off))
    f=open('k8cand_%d.txt'%n,'w'); c=0
    for i,g in enumerate(mine):
        for z in g:
            nb=list(g[z])
            for p in parts(len(nb)):
                if max(p,default=0)>=8: continue
                H=[(a,b) for a,b in g.edges if z not in (a,b)]
                # clique vertices: z itself plus n..n+6
                cl=[z]+list(range(n,n+7))
                H+=[(cl[a],cl[b]) for a in range(8) for b in range(a)]+[(x,cl[q]) for x,q in zip(nb,p)]
                assert len(H)==e+28
                f.write('%d %d %s %d %d\n'%(n+7,len(H),' '.join('%d-%d'%t for t in H),0 if oncyc(g,z,7) else 1,i)); c+=1
    print('  candidates over ALL z:',c)
