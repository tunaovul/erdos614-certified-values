"""Referee check of Lemma R: F(g,beta) = min order of a graph with girth >= g and cycle rank >= beta,
computed independently by enumerating all connected cubic multigraphs (loops, multi-edges allowed) on
2(b-1) vertices, assigning non-negative integer lengths (0 = contracted edge, which yields every kernel of
min degree >= 3), every cycle of total length >= g, minimising total length (MILP, HiGHS).
order = total length - b + 1.  Components of rank 1 are cycles (g vertices).  F = min over partitions."""
import sys, itertools
import numpy as np
import networkx as nx
from scipy.optimize import milp, LinearConstraint, Bounds

def gen_cubic(n):
    """All connected cubic multigraphs on n labelled vertices in a BFS-like canonical-ish labelling
    (every graph appears at least once up to isomorphism)."""
    out=set()
    deg=[0]*n
    edges=[]
    def rec(seen):
        # smallest vertex with free stub
        v=next((i for i in range(seen) if deg[i]<3),None)
        if v is None:
            if seen==n: out.add(tuple(sorted(edges)))
            return   # closed component before using all vertices -> disconnected, drop
        # targets: itself (loop), any seen vertex w>v with free stub, or first unseen
        cands=[]
        if deg[v]<=1: cands.append(v)
        cands+= [w for w in range(v+1,seen) if deg[w]<3]
        if seen<n: cands.append(seen)
        for w in cands:
            if w==v:
                deg[v]+=2; edges.append((v,v)); rec(seen); edges.pop(); deg[v]-=2
            else:
                deg[v]+=1; deg[w]+=1; edges.append((v,w))
                rec(max(seen,w+1))
                edges.pop(); deg[v]-=1; deg[w]-=1
    rec(1)
    return out

def dedupe(graphs,n):
    buckets={}
    reps=[]
    for E in graphs:
        G=nx.MultiGraph(); G.add_nodes_from(range(n)); G.add_edges_from(E)
        # simple graph with multiplicity/loop labels for hashing
        S=nx.Graph(); S.add_nodes_from(range(n))
        for i in range(n): S.nodes[i]['l']=str(sum(1 for e in E if e==(i,i)))
        for a,b in set(E):
            if a!=b: S.add_edge(a,b,m=str(E.count((a,b))))
        h=nx.weisfeiler_lehman_graph_hash(S,node_attr='l',edge_attr='m',iterations=4)
        ok=True
        for S2 in buckets.get(h,[]):
            if nx.is_isomorphic(S,S2,node_match=lambda x,y:x['l']==y['l'],edge_match=lambda x,y:x['m']==y['m']):
                ok=False;break
        if ok:
            buckets.setdefault(h,[]).append(S); reps.append(E)
    return reps

def cycle_space(n,E):
    """All nonzero even edge sets (as 0/1 vectors) of the multigraph."""
    parent=list(range(n))
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    tree=[];co=[]
    adj={i:[] for i in range(n)}
    for idx,(a,b) in enumerate(E):
        ra,rb=find(a),find(b)
        if ra!=rb:
            parent[ra]=rb; tree.append(idx); adj[a].append((b,idx)); adj[b].append((a,idx))
        else: co.append(idx)
    def path(a,b):
        # edges of tree path a..b
        stack=[(a,-1,[])]
        while stack:
            x,p,pe=stack.pop()
            if x==b: return pe
            for y,idx in adj[x]:
                if idx!=p: stack.append((y,idx,pe+[idx]))
        raise RuntimeError
    fund=[]
    for idx in co:
        a,b=E[idx]
        m=1<<idx
        if a!=b:
            for j in path(a,b): m^=1<<j
        fund.append(m)
    rows=set()
    for r in range(1,len(fund)+1):
        for comb in itertools.combinations(fund,r):
            m=0
            for c in comb: m^=c
            rows.add(m)
    assert 0 not in rows
    # keep only minimal supports (simple cycles): a set is a simple cycle iff no other row is a proper subset
    rows=sorted(rows,key=lambda x:bin(x).count('1'))
    simple=[]
    for m in rows:
        if not any((s&m)==s for s in simple): simple.append(m)
    return simple

def minlen(n,E,g,cyc):
    ne=len(E)
    A=np.array([[ (m>>j)&1 for j in range(ne)] for m in cyc],dtype=float)
    res=milp(c=np.ones(ne),constraints=LinearConstraint(A,lb=g,ub=np.inf),integrality=np.ones(ne),bounds=Bounds(0,np.inf))
    assert res.success
    v=round(res.fun)
    x=np.round(res.x)
    assert (A@x>=g-1e-9).all() and abs(x.sum()-v)<1e-9
    return v

def M(g): return (2+g%2)*2**(g//2)-2
def H4(k): return -(-9*k//4)-3+(k%4==3)
def A4(g): return -(-9*g//4)-3

if __name__=='__main__':
    bmax=int(sys.argv[1]) if len(sys.argv)>1 else 6
    gs=list(range(3,int(sys.argv[2])+1 if len(sys.argv)>2 else 15))
    Fc={g:{1:g} for g in gs}
    for b in range(2,bmax+1):
        n=2*(b-1)
        raw=gen_cubic(n); reps=dedupe(raw,n)
        print('rank',b,'cubic multigraphs on',n,'vertices: labelled forms',len(raw),'iso classes',len(reps),flush=True)
        data=[(E,cycle_space(n,list(E))) for E in reps]
        for g in gs:
            best=min(minlen(n,E,g,cyc) for E,cyc in data)
            Fc[g][b]=best-b+1
    # partitions
    F={}
    for g in gs:
        F[g]={0:0}
        for b in range(1,bmax+1):
            F[g][b]=min(Fc[g][c]+F[g][b-c] for c in range(1,b+1))
    print('g : F(g,1..%d)  [connected-only Fc]'%bmax)
    bad=0
    for g in gs:
        print(g,[F[g][b] for b in range(1,bmax+1)],[Fc[g][b] for b in range(1,bmax+1)],'M=',M(g),'A4=',A4(g),'H4=',H4(g))
        # monotone sanity
        for b in range(2,bmax+1): assert F[g][b]>=F[g][b-1]
        # (5)
        if F[g][2]!=-(-3*g//2)-1 or F[g][3]!=2*g-2: print('  NOTE: A2/A3 not attained/violated',F[g][2],F[g][3])
        if g>=5:
            base=H4(g) if g>=7 else A4(g)
            if F[g][4]<base: print('  VIOLATION base',g); bad+=1
            if F[g][4]!=base: print('  note: base not tight at g=%d: true %d vs %d'%(g,F[g][4],base))
            for b in range(5,bmax+1):
                if 2*(b-1)<M(g):
                    if F[g][b]<base+b-4: print('  VIOLATION Lemma R g=%d beta=%d: F=%d < %d'%(g,b,F[g][b],base+b-4)); bad+=1
                else:
                    print('  (side condition fails at beta=%d: F=%d vs base+beta-4=%d)'%(b,F[g][b],base+b-4))
    print('violations:',bad)
    import json; json.dump({str(g):F[g] for g in gs},open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/F.json','w'))
