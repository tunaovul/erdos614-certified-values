// reads lines: n then n adjacency masks; prints mask of core orders. repeated until EOF
#include <stdio.h>
#include <stdint.h>
int main(){ int n; while(scanf("%d",&n)==1){ uint32_t adj[32]; for(int i=0;i<n;i++){unsigned a; scanf("%u",&a); adj[i]=a;}
  uint64_t om=0; for(uint32_t S=1;S<(1u<<n);S++){ int ok=1; for(uint32_t r=S;r;r&=r-1){int v=__builtin_ctz(r); if(__builtin_popcount(adj[v]&S)<2){ok=0;break;}} if(ok) om|=1ULL<<__builtin_popcount(S);} 
  printf("%llu\n",(unsigned long long)om);} return 0; }
