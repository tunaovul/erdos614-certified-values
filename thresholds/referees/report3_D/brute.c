// exhaustive: count vertex subsets of size r inducing min degree >= 2. input: n e r, then edges.
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
typedef unsigned long long u64;
int main(int argc,char**argv){int n,e,r;FILE*f=fopen(argv[1],"r");if(fscanf(f,"%d %d %d",&n,&e,&r)!=3)return 1;
 static u64 adj[64];for(int i=0;i<e;i++){int a,b;if(fscanf(f,"%d %d",&a,&b)!=2)return 1;if(a==b||(adj[a]>>b&1)){printf("not simple\n");return 2;}adj[a]|=1ULL<<b;adj[b]|=1ULL<<a;}
 int rr=argc>2?atoi(argv[2]):r; u64 cnt=0,tot=0; u64 S=(1ULL<<rr)-1, lim=1ULL<<n;
 while(S<lim){tot++;u64 T=S;int ok=1;while(T){int v=__builtin_ctzll(T);T&=T-1;if(__builtin_popcountll(adj[v]&S)<2){ok=0;break;}}cnt+=ok;
  u64 c=S&-S,q=S+c;S=(((q^S)>>2)/c)|q;}
 printf("%s n=%d e=%d r=%d subsets=%llu cores=%llu\n",argv[1],n,e,rr,tot,cnt);return 0;}
