# Referee's own enumeration of connected cubic multigraphs (loops, parallel edges) on 2..12 vertices.
# Method: edge-insertion from the previous level (different from the BFS/prefix generator in cubgen).
#  op1: pick two edge slots (two distinct edges, or the same edge twice), subdivide each, join the new vertices
#  op2: subdivide an edge with new vertex x, add new vertex y, edge xy and a loop at y
# Completeness: a connected cubic multigraph on >=4 vertices with a loop at y (nbr x) reduces by deleting y and
# suppressing x; a loopless one has a non-bridge edge uv, delete it and suppress u,v. Both stay connected, cubic.
import itertools, pickle, sys
from collections import defaultdict
def canon_inv(n,E):
    # walk-count invariant: per-vertex closed-walk counts of lengths 1..8 plus multiset of (i,j) patterns
    A=[[0]*n for _ in range(n)]
    for a,b in E:
        if a==b: A[a][a]+=2
        else: A[a][b]+=1; A[b][a]+=1
    P=[row[:] for row in A]; sig=[[ ] for _ in range(n)]
    for _ in range(8):
        for i in range(n): sig[i].append(P[i][i])
        P=[[sum(P[i][k]*A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    loops=[sum(1 for a,b in E if a==b==i) for i in range(n)]
    return tuple(sorted(tuple(s)+(l,) for s,l in zip(sig,loops))), [tuple(s)+(l,) for s,l in zip(sig,loops)]
def mat(n,E):
    A=[[0]*n for _ in range(n)]
    for a,b in E:
        if a==b: A[a][a]+=1
        else: A[a][b]+=1; A[b][a]+=1
    return A
def iso(n,E1,s1,E2,s2):
    A=mat(n,E1); B=mat(n,E2)
    perm=[-1]*n; used=[False]*n
    order=sorted(range(n),key=lambda i:s1[i])
    def rec(idx):
        if idx==n: return True
        i=order[idx]
        for j in range(n):
            if used[j] or s1[i]!=s2[j] or A[i][i]!=B[j][j]: continue
            ok=True
            for q in range(idx):
                p=order[q]
                if A[i][p]!=B[j][perm[p]]: ok=False;break
            if ok:
                perm[i]=j; used[j]=True
                if rec(idx+1): return True
                perm[i]=-1; used[j]=False
        return False
    return rec(0)
def dedupe(n,L):
    buckets=defaultdict(list); out=[]
    for E in L:
        key,s=canon_inv(n,E)
        for (E2,s2) in buckets[key]:
            if iso(n,E,s,E2,s2): break
        else:
            buckets[key].append((E,s)); out.append(E)
    return out
def expand(n,E):
    res=[]; m=len(E); x,y=n,n+1
    for i in range(m):
        a,b=E[i]
        rest=E[:i]+E[i+1:]
        # same edge twice: a-x-y-b plus parallel xy
        res.append(rest+[(a,x),(x,y),(x,y),(y,b)])
        # op2
        res.append(rest+[(a,x),(x,b),(x,y),(y,y)])
        for j in range(i+1,m):
            c,d=E[j]; rest2=E[:i]+E[i+1:j]+E[j+1:]
            res.append(rest2+[(a,x),(x,b),(c,y),(y,d),(x,y)])
    return res
if __name__=='__main__':
    levels={2:[[(0,1),(0,1),(0,1)],[(0,0),(0,1),(1,1)]]}
    n=2
    while n<12:
        raw=[]
        for E in levels[n]: raw+=expand(n,E)
        levels[n+2]=dedupe(n+2,[[tuple(sorted(e)) for e in E] for E in raw]); n+=2
        print(n,len(raw),len(levels[n]),flush=True)
    pickle.dump(levels,open("mykernels.pkl","wb"))
