// Independent check of the K4-subdivision + clique-bridge construction (REPORT2 section 4).
// For k and lengths (x,y,z): build B0 = K4 subdivided, opposite edges equal lengths.
// Enumerate ALL subsets Y of V(B0). Record
//   core orders of B0 (all degrees in Y >= 2),
//   for each vertex w: sizes |Y| such that all degrees >=2 except w with degree exactly 1 ("near-core at w").
// The joined graph K_{k+1} + bridge(c,w) + B0 has a core of order m=k+2 iff
//   B0 has a core of order m, or
//   B0 has a core Y with 1<=|Y|<=m-3 (clique part of size m-|Y| in [3,m-1]), or
//   B0 has a near-core at w of order |Y|<=m-3 (clique part contains c, size m-|Y| in [3,m-1]).
// (Clique part A needs |A|>=3; |A|<=k+1=m-1.)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
int main(int argc,char**argv){
  int k=atoi(argv[1]),L[3]={atoi(argv[2]),atoi(argv[3]),atoi(argv[4])};
  int m=k+2;
  // K4 vertices 0..3; opposite pairs: (01,23) length L0, (02,13) L1, (03,12) L2
  int pairs[6][3]={{0,1,0},{2,3,0},{0,2,1},{1,3,1},{0,3,2},{1,2,2}};
  int n=4; u32 adj[32]; memset(adj,0,sizeof adj); int ne=0;
  int theta=(argc>5);
  if(theta){ n=2; for(int e=0;e<3;e++){int prev=0; for(int i=1;i<L[e];i++){int v=n++; adj[prev]|=1u<<v; adj[v]|=1u<<prev; prev=v; ne++;} adj[prev]|=1u<<1; adj[1]|=1u<<prev; ne++;} }
  else for(int e=0;e<6;e++){
    int a=pairs[e][0],b=pairs[e][1],len=L[pairs[e][2]];
    int prev=a;
    for(int i=1;i<len;i++){int v=n++; adj[prev]|=1u<<v; adj[v]|=1u<<prev; prev=v; ne++;}
    adj[prev]|=1u<<b; adj[b]|=1u<<prev; ne++;
  }
  if(!theta&&(n!=2*k-2||ne!=2*k)){printf("size mismatch n=%d e=%d\n",n,ne);return 1;}
  // girth via BFS
  int girth=1000;
  for(int s=0;s<n;s++){int dist[32],par[32],q[32],h=0,t=0;for(int i=0;i<n;i++)dist[i]=-1;dist[s]=0;par[s]=-1;q[t++]=s;
    while(h<t){int v=q[h++];for(int w=0;w<n;w++)if(adj[v]>>w&1){if(dist[w]<0){dist[w]=dist[v]+1;par[w]=v;q[t++]=w;}else if(par[v]!=w){int c=dist[v]+dist[w]+1;if(c<girth)girth=c;}}}}
  static char core[64]; static char near[32][64]; memset(core,0,sizeof core); memset(near,0,sizeof near);
  u32 lim=1u<<n;
  for(u32 Y=1;Y<lim;Y++){
    int def=-1,bad=0;
    u32 r=Y;
    while(r){int v=__builtin_ctz(r);r&=r-1;int d=__builtin_popcount(adj[v]&Y);
      if(d<2){ if(d==0||def>=0){bad=1;break;} def=v; } }
    if(bad)continue;
    int sz=__builtin_popcount(Y);
    if(def<0)core[sz]=1; else near[def][sz]=1;
  }
  printf("k=%d lengths=(%d,%d,%d) n=%d e=%d girth=%d core orders:",k,L[0],L[1],L[2],n,ne,girth);
  for(int i=0;i<=n;i++)if(core[i])printf(" %d",i);
  int ok=1;
  if(core[m])ok=0;
  for(int i=1;i<=m-3;i++)if(core[i])ok=0;
  int badw=0;
  for(int w=0;w<n;w++){int b=0;for(int i=1;i<=m-3;i++)if(near[w][i])b=1; if(b)badw++;}
  printf(" | m=%d m-core-in-B0=%d small-core=%d bridge endpoints failing=%d/%d | saving=%d => %s\n",m,core[m],!ok&&!core[m],badw,n,ne-n+1,(ok&&badw==0)?"OK":"FAIL");
  return 0;
}
