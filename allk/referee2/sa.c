// annealing lower bounds for ex*(N,r): max edges, no r-set with induced min degree>=2
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int N,R; unsigned adj[20];
static unsigned long long s=88172645463325252ULL; static inline unsigned rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return (unsigned)(s>>11);}
// does a core of order R containing u and v exist (after edge uv added)?
int bad(int u,int v){ unsigned must=(1u<<u)|(1u<<v); unsigned full=(1u<<N)-1;
  // enumerate R-subsets containing must: choose R-2 from the rest
  int rest[20],nr=0; for(int i=0;i<N;i++) if(!(must>>i&1)) rest[nr++]=i;
  int k=R-2; if(k>nr) return 0; if(k==0){ return 0; }
  unsigned x=(1u<<k)-1, lim=1u<<nr;
  while(x<lim){ unsigned S=must,y=x; while(y){int b=__builtin_ctz(y);y&=y-1;S|=1u<<rest[b];}
    int ok=1; unsigned t=S; while(t){int b=__builtin_ctz(t);t&=t-1; if(__builtin_popcount(adj[b]&S)<2){ok=0;break;}}
    if(ok) return 1;
    unsigned c=x&-x, rr=x+c; x=(((rr^x)>>2)/c)|rr; }
  return 0; }
int main(int c,char**v){ N=atoi(v[1]);R=atoi(v[2]); long iters=atol(v[3]); int restarts=atoi(v[4]); s^=atoi(v[5])*2654435761ULL; int mode=c>6?atoi(v[6]):0;
  int best=0; unsigned bestadj[20];
  for(int rs=0;rs<restarts;rs++){ for(int i=0;i<N;i++)adj[i]=0; int e=0;
    if(mode==1 || (mode==2 && (rs&1))){ // seed: clique on R-1 vertices
      for(int i=0;i<R-1&&i<N;i++)for(int j=i+1;j<R-1&&j<N;j++){adj[i]|=1u<<j;adj[j]|=1u<<i;e++;} }
    double T0=1.2,T1=0.15;
    for(long it=0;it<iters;it++){ double T=T0+(T1-T0)*it/iters; int u=rnd()%N,w=rnd()%N; if(u==w)continue;
      if(adj[u]>>w&1){ if((rnd()&0xffffff)/16777216.0<exp(-1.0/T)){adj[u]^=1u<<w;adj[w]^=1u<<u;e--;} }
      else { adj[u]|=1u<<w;adj[w]|=1u<<u; if(bad(u,w)){adj[u]^=1u<<w;adj[w]^=1u<<u;} else {e++; if(e>best){best=e;for(int i=0;i<N;i++)bestadj[i]=adj[i];}} } }
  }
  printf("%d %d %d",N,R,best); for(int i=0;i<N;i++)printf(" %x",bestadj[i]); printf("\n"); return 0;}
