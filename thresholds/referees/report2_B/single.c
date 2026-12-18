// Singleton check (REPORT2 section 5.2): no graph on 9 vertices with 12 edges,
// min degree >= 2, and no core of order 3, 4 or 6.
// Enumerate all labelled triangle-free, C4-free graphs with 12 edges (order 3 / order 4 cores
// are exactly triangles / graphs containing C4), then test min degree and 6-cores exhaustively.
#include <stdio.h>
#include <string.h>
#define N 9
int eu[36],ev[36],ne=0; unsigned adj[N]; long long leaves=0,mindeg_ok=0,surv=0;
static int has6core(void){
  for(unsigned X=0;X<(1u<<N);X++){ if(__builtin_popcount(X)!=6)continue; int ok=1;
    for(int v=0;v<N&&ok;v++) if(X>>v&1) if(__builtin_popcount(adj[v]&X)<2) ok=0;
    if(ok) return 1;}
  return 0;
}
static void rec(int idx,int cnt){
  if(cnt==12){ leaves++; for(int v=0;v<N;v++) if(__builtin_popcount(adj[v])<2) return; mindeg_ok++;
    if(!has6core()){ surv++; printf("SURVIVOR:"); for(int v=0;v<N;v++)printf(" %x",adj[v]); printf("\n"); }
    return; }
  if(36-idx<12-cnt) return;
  rec(idx+1,cnt);
  int a=eu[idx],b=ev[idx];
  if(adj[a]&adj[b]) return; // triangle
  // C4 through new edge ab: exists x~a (x!=b), y~b (y!=a), x~y
  unsigned na=adj[a],nb=adj[b];
  for(unsigned r=na;r;r&=r-1){int x=__builtin_ctz(r); if(adj[x]&nb) return;}
  adj[a]|=1u<<b; adj[b]|=1u<<a;
  rec(idx+1,cnt+1);
  adj[a]&=~(1u<<b); adj[b]&=~(1u<<a);
}
int main(){ for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){eu[ne]=i;ev[ne]=j;ne++;}
  memset(adj,0,sizeof adj); rec(0,0);
  printf("labelled girth>=5 graphs on 9 vertices with 12 edges: %lld; with min degree>=2: %lld; avoiding 6-cores: %lld\n",leaves,mindeg_ok,surv);
  return 0; }
