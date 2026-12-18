"""For each girth>=7 graph in girth<n>.log with exactly e edges: list vertices z lying on no 7-cycle
(candidates for the contraction vertex of a complete 8-core), and whether the graph has a 9-cycle."""
import sys
def on_cycle(adj,z,L):
    n=len(adj)
    def dfs(x,seen,d):
        if d==L: return bool(adj[x]>>z&1)
        return any(dfs(y,seen|1<<y,d+1) for y in range(n) if adj[x]>>y&1 and not seen>>y&1)
    return dfs(z,1<<z,1)
def scan(n,e):
    tot=0; good=[]
    for l in open("girth%d.log"%n):
        if not l.startswith("FINAL"): continue
        a=l.split()
        if int(a[1])!=e: continue
        adj=[int(x,16) for x in a[2:]]; tot+=1
        zs=[z for z in range(n) if not on_cycle(adj,z,7)]
        if zs: good.append((adj,zs))
    return tot,good
if __name__=="__main__":
    n,e=int(sys.argv[1]),int(sys.argv[2])
    tot,good=scan(n,e)
    print("n=%d e=%d: %d labelled graphs, %d have a vertex on no 7-cycle"%(n,e,tot,len(good)))
    for adj,zs in good[:3]:
        print("  z=",zs,"deg",[bin(adj[z]).count("1") for z in zs],"adj",[hex(x) for x in adj])
