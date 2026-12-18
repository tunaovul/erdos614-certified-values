# all connected cubic multigraphs (loops and parallel edges allowed) on n vertices, up to isomorphism
import sys, itertools, pickle
import networkx as nx
def gen(n):
    deg=[0]*n; edges=[]; out=[]
    def rec(i):
        if i==n:
            out.append(tuple(edges)); return
        if i>0 and deg[i]==0: return
        r=3-deg[i]
        if r==0: rec(i+1); return
        for loop in ((0,1) if r>=2 else (0,)):
            rr=r-2*loop
            touched=[j for j in range(i+1,n) if 0<deg[j]<3]
            fresh=[j for j in range(i+1,n) if deg[j]==0]
            cand=touched+fresh
            # choose multiplicities
            def choose(idx,left,pick,nfresh):
                if left==0:
                    yield list(pick); return
                if idx==len(cand): return
                j=cand[idx]
                isf=deg[j]==0
                # fresh vertices must be used in order: can use fresh[t] only if fresh[0..t-1] used
                maxm=min(left,3-deg[j])
                if isf and j!=fresh[nfresh]: maxm=0
                for mlt in range(maxm,-1,-1):
                    if mlt: pick.append((j,mlt))
                    yield from choose(idx+1,left-mlt,pick,nfresh+(1 if (isf and mlt) else 0))
                    if mlt: pick.pop()
            for pick in list(choose(0,rr,[],0)):
                ne=0
                if loop: edges.append((i,i)); deg[i]+=2; ne+=1
                for j,mlt in pick:
                    for _ in range(mlt): edges.append((i,j)); ne+=1
                    deg[j]+=mlt; deg[i]+=mlt
                rec(i+1)
                for j,mlt in pick: deg[j]-=mlt; deg[i]-=mlt
                if loop: deg[i]-=2
                del edges[len(edges)-ne:]
    rec(0)
    return out
def inv(E,n):
    loops=sorted(sum(1 for a,b in E if a==b==v) for v in range(n))
    from collections import Counter
    c=Counter(tuple(sorted(e)) for e in E)
    G=nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from((a,b) for a,b in E if a!=b)
    tri=sum(nx.triangles(G).values())
    sp=tuple(sorted(tuple(sorted(d.values())) for _,d in nx.all_pairs_shortest_path_length(G)))
    return (sum(loops),tuple(sorted(c.values())),tri,sp)
def dedupe(L,n):
    buckets={}
    reps=[]
    for E in L:
        G=nx.MultiGraph(); G.add_nodes_from(range(n)); G.add_edges_from(E)
        if not nx.is_connected(G): continue
        k=inv(E,n)
        for H in buckets.setdefault(k,[]):
            if nx.is_isomorphic(G,H[1]): break
        else:
            buckets[k].append((E,G)); reps.append(E)
    return reps
if __name__=="__main__":
    res={}
    for n in (2,4,6,8,10):
        L=gen(n); R=dedupe(L,n); res[n]=R
        print(n,len(L),len(R),flush=True)
    pickle.dump(res,open("cubic.pkl","wb"))
