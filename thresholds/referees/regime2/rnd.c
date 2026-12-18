// random maximal tight graphs (random edge order, keep an edge iff graph stays tight); check e <= (3n-girth)/2
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define PC __builtin_popcount
static int n; static unsigned adj[20];
static uint64_t s=88172645463325252ULL; static uint64_t rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
static int girthf(){int best=99;for(int st=0;st<n;st++){int d[20],par[20],q[20],h=0,t=0;for(int i=0;i<n;i++)d[i]=-1;d[st]=0;par[st]=-1;q[t++]=st;
 while(h<t){int u=q[h++];for(int v=0;v<n;v++)if((adj[u]>>v)&1){if(d[v]<0){d[v]=d[u]+1;par[v]=u;q[t++]=v;}else if(par[u]!=v){int c=d[u]+d[v]+1;if(c<best)best=c;}}}}return best;}
static int tight(unsigned*orders){unsigned o=0;for(unsigned B=1;B<(1u<<n);B++){int ok=1;unsigned t=B;while(t){int v=__builtin_ctz(t);t&=t-1;if(PC(adj[v]&B)<2){ok=0;break;}}if(!ok)continue;o|=1u<<PC(B);
  unsigned c=~B&((1u<<n)-1);while(c){int w=__builtin_ctz(c);c&=c-1;if(PC(adj[w]&B)>=2)return 0;}}if(orders)*orders=o;return 1;}
int main(int argc,char**argv){n=atoi(argv[1]);int trials=atoi(argv[2]);s^=atol(argv[3])*0x9E3779B97F4A7C15ULL;int E=n*(n-1)/2,eu[200],ev[200],k=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){eu[k]=i;ev[k]=j;k++;}
 int hist[64]={0};long bad=0;int maxe=0;int me=-1,mo=-1;
 for(int t=0;t<trials;t++){memset(adj,0,sizeof adj);int ord[200];for(int i=0;i<E;i++)ord[i]=i;for(int i=E-1;i>0;i--){int j=rnd()%(i+1);int x=ord[i];ord[i]=ord[j];ord[j]=x;}
  int e=0;int bias=t%3; // bias 1: bipartite-only edges (all-even family); bias 2: triangle-rich start (windmill-ish)
  for(int i=0;i<E;i++){int u=eu[ord[i]],v=ev[ord[i]];if(bias==1&&((u^v)&1)==0)continue;adj[u]|=1u<<v;adj[v]|=1u<<u;if(tight(0))e++;else{adj[u]&=~(1u<<v);adj[v]&=~(1u<<u);}}
  int g=girthf();unsigned o;tight(&o);if(g<99&&2*e>3*n-g){bad++;printf("VIOLATION e=%d g=%d\n",e,g);}
  if(e>maxe)maxe=e;hist[e]++;
  int ev_=1,od=1;for(int j=1;j<=n;j++)if((o>>j)&1){if(j&1)ev_=0;else od=0;}
  if(o&&ev_&&e>me)me=e;if(o&&od&&e>mo)mo=e;}
 printf("n=%d trials=%d violations=%ld max e=%d (floor(3(n-1)/2)=%d) all-even max=%d all-odd max=%d ; e histogram:",n,trials,bad,maxe,3*(n-1)/2,me,mo);for(int i=0;i<64;i++)if(hist[i])printf(" %d:%d",i,hist[i]);printf("\n");}
