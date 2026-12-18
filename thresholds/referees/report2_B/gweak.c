// Brute force G_weak for small m: max edges over ALL labelled graphs on n vertices with min degree>=2
// and no core of order m.  Usage: gweak n m
#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){int n=atoi(argv[1]),m=atoi(argv[2]);int E=n*(n-1)/2;int eu[40],ev[40],k=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){eu[k]=i;ev[k]=j;k++;}
 unsigned sub[20000];int ns=0;for(unsigned X=0;X<(1u<<n);X++)if(__builtin_popcount(X)==m)sub[ns++]=X;
 int best=-1;int thr=atoi(argv[3]);
 for(unsigned long long g=0;g<(1ULL<<E);g++){int e=__builtin_popcountll(g);if(e<thr||e<=best)continue;
  unsigned adj[10]={0};unsigned long long r=g;while(r){int i=__builtin_ctzll(r);r&=r-1;adj[eu[i]]|=1u<<ev[i];adj[ev[i]]|=1u<<eu[i];}
  int ok=1;for(int v=0;v<n;v++)if(__builtin_popcount(adj[v])<2){ok=0;break;} if(!ok)continue;
  for(int i=0;i<ns&&ok;i++){unsigned X=sub[i];int c=1;for(int v=0;v<n;v++)if(X>>v&1)if(__builtin_popcount(adj[v]&X)<2){c=0;break;} if(c)ok=0;}
  if(ok)best=e;}
 printf("n=%d m=%d: max edges of a core without m-core (searched e>=%d): %d\n",n,m,thr,best);return 0;}
