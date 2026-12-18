// Plain exhaustive enumeration of all vertex subsets; histogram of core orders (min degree >= 2 induced).
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); int n,e; fscanf(f,"%d %d",&n,&e);
  uint64_t adj[64]={0}; for(int i=0;i<e;i++){int x,y; fscanf(f,"%d %d",&x,&y); adj[x]|=1ULL<<y; adj[y]|=1ULL<<x;}
  if(n>34){fprintf(stderr,"too big\n");return 1;}
  uint64_t hist[65]={0};
  for(uint64_t S=1;S<(1ULL<<n);S++){
    uint64_t T=S; int ok=1;
    while(T){int v=__builtin_ctzll(T); T&=T-1; if(__builtin_popcountll(adj[v]&S)<2){ok=0;break;}}
    if(ok) hist[__builtin_popcountll(S)]++;
  }
  printf("n=%d e=%d core orders:",n,e);
  for(int i=0;i<=n;i++) if(hist[i]) printf(" %d(%llu)",i,(unsigned long long)hist[i]);
  printf("\n"); return 0;
}
