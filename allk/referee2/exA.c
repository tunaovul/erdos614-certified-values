// exhaustive: for N (7 or 8), every graph with exactly E edges: record set of core orders; report which orders r are missed by some graph
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int N,E; int eu[40],ev[40],ne;
int main(int c,char**v){N=atoi(v[1]);E=atoi(v[2]);ne=0;for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){eu[ne]=i;ev[ne]=j;ne++;}
 long long miss[20]={0},tot=0; int minspecmask=-1;
 // gosper over edge subsets of size E
 unsigned long long x=(1ULL<<E)-1, lim=1ULL<<ne;
 int nsub=1<<N; static int pc[1<<12]; for(int s=0;s<nsub;s++)pc[s]=__builtin_popcount(s);
 while(x<lim){ int adj[12]={0}; unsigned long long y=x; while(y){int b=__builtin_ctzll(y);y&=y-1;adj[eu[b]]|=1<<ev[b];adj[ev[b]]|=1<<eu[b];}
  int spec=0; for(int s=7;s<nsub;s++){ if(pc[s]<3||(spec>>pc[s]&1))continue; int ok=1,t=s; while(t){int b=__builtin_ctz(t);t&=t-1; if(pc[adj[b]&s]<2){ok=0;break;}} if(ok)spec|=1<<pc[s]; }
  tot++; for(int r=3;r<=N;r++) if(!(spec>>r&1)) miss[r]++;
  unsigned long long cc=x&-x, rr=x+cc; x=(((rr^x)>>2)/cc)|rr; }
 printf("N=%d E=%d graphs=%lld\n",N,E,tot); for(int r=3;r<=N;r++)printf(" order %d: missed by %lld graphs\n",r,miss[r]); return 0;}
