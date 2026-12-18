// count m-subsets of an n-vertex graph (n<=64) inducing minimum degree >= 2. Referee's own brute force.
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); int n,e,m; if(fscanf(f,"%d %d %d",&n,&e,&m)!=3) return 1;
  if(argc>2) m=atoi(argv[2]);
  uint64_t adj[64]={0};
  for(int i=0;i<e;i++){int a,b; if(fscanf(f,"%d %d",&a,&b)!=2) return 1; adj[a]|=1ULL<<b; adj[b]|=1ULL<<a;}
  uint64_t S=(m==64)?~0ULL:((1ULL<<m)-1), lim=(n==64)?0:(1ULL<<n), cnt=0, tot=0;
  while(n==64 || S<lim){
    tot++;
    uint64_t t=S; int ok=1;
    while(t){ int v=__builtin_ctzll(t); t&=t-1; if(__builtin_popcountll(adj[v]&S)<2){ok=0;break;} }
    cnt+=ok;
    uint64_t c=S&-S, r=S+c; if(r==0||r<S) break; S=(((r^S)>>2)/c)|r;
  }
  printf("n=%d m=%d subsets=%llu cores=%llu\n",n,m,(unsigned long long)tot,(unsigned long long)cnt);
  return 0;
}
