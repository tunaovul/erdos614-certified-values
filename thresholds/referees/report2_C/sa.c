// Heuristic search (referee C): graph on n vertices, E edges, minimise number of r-cores (induced min-degree>=2 sets of order exactly r).
// usage: sa n r E seed steps start(0=random,1=K_{r-1}+random) T0
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static int n,r; static uint32_t adj[32];
static uint64_t rs; static inline uint64_t rnd(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static long count(long cap){ long c=0; uint32_t S=(1u<<r)-1, lim=1u<<n;
  while(S<lim){ uint32_t T=S; int ok=1; while(T){int v=__builtin_ctz(T);T&=T-1; if(__builtin_popcount(adj[v]&S)<2){ok=0;break;}}
    if(ok){ if(++c>cap) return c; }
    uint32_t x=S&-S, y=S+x; S=(((S^y)>>2)/x)|y; }
  return c; }
int main(int argc,char**argv){ n=atoi(argv[1]); r=atoi(argv[2]); int E=atoi(argv[3]); rs=strtoull(argv[4],0,10)*0x9E3779B97F4A7C15ULL+1; long steps=atol(argv[5]); int start=atoi(argv[6]); double T0=atof(argv[7]);
  int e=0;
  if(start==1){ for(int i=0;i<r-1;i++)for(int j=0;j<i;j++){adj[i]|=1u<<j;adj[j]|=1u<<i;e++;} }
  while(e<E){int a=rnd()%n,b=rnd()%n; if(a==b||(adj[a]>>b&1))continue; adj[a]|=1u<<b;adj[b]|=1u<<a;e++;}
  long cur=count(1L<<60), best=cur;
  for(long s=0;s<steps&&cur>0;s++){ double T=T0*(1.0-(double)s/steps)+0.05;
    int a,b,c,d; do{a=rnd()%n;b=rnd()%n;}while(a==b||!(adj[a]>>b&1)); do{c=rnd()%n;d=rnd()%n;}while(c==d||(adj[c]>>d&1)||(c==a&&d==b)||(c==b&&d==a));
    adj[a]^=1u<<b;adj[b]^=1u<<a;adj[c]^=1u<<d;adj[d]^=1u<<c;
    double u=(double)(rnd()>>11)/9007199254740992.0; long cap=cur+(long)(-T*log(u+1e-300))+1;
    long nw=count(cap);
    if(nw<=cap-1||nw<=cur){cur=nw; if(cur<best)best=cur;}
    else {adj[a]^=1u<<b;adj[b]^=1u<<a;adj[c]^=1u<<d;adj[d]^=1u<<c;}
  }
  printf("n=%d r=%d E=%d seed=%s start=%d best=%ld final=%ld\n",n,r,E,argv[4],start,best,cur);
  if(cur==0){ for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(adj[i]>>j&1)printf("%d-%d ",i,j); printf("\n"); int dg[32]; for(int i=0;i<n;i++)printf("%d ",__builtin_popcount(adj[i])); printf("\n");}
  return 0; }
