// brute-force test of the two deletion rules of REPORT3 sec 4.2 on all cores S with t vertices
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static int C2(int v){return v*(v-1)/2;}
int main(int argc,char**argv){int t=atoi(argv[1]);int ne=C2(t);int ea[40],eb[40],k=0;
 for(int a=0;a<t;a++)for(int b=a+1;b<t;b++){ea[k]=a;eb[k]=b;k++;}
 int i=(t-1)/2, ip=(t-4)/4+1; int thrA=C2(t-i)+2*i, thrB=C2(t-ip)+3*ip;
 u64 nA=0,nB=0,fA=0,fB=0,cores=0; u64 sharpA=0, sharpB=0; // failures at s == threshold (sharpness)
 for(u64 g=0;g<(1ULL<<ne);g++){int s=__builtin_popcountll(g); if(s<t) continue; if(s<thrA && s<thrB) continue;
  unsigned adj[10]={0};for(int e=0;e<ne;e++)if(g>>e&1){adj[ea[e]]|=1u<<eb[e];adj[eb[e]]|=1u<<ea[e];}
  int ok=1;for(int v=0;v<t;v++)if(__builtin_popcount(adj[v])<2){ok=0;break;} if(!ok)continue; cores++;
  unsigned full=(1u<<t)-1;
  int doA=s>=thrA, doB=s>=thrB;
  for(int a=0;a<t;a++)for(int b=a;b<t;b++){
    if(doA){int found=0;for(int w=0;w<t&&!found;w++){if(w==a||w==b)continue;unsigned R=full&~(1u<<w);int good=1;
       for(int v=0;v<t&&good;v++){if(v==w)continue;int d=__builtin_popcount(adj[v]&R)+(v==a)+(v==b);if(d<2)good=0;}
       found=good;}
      if(s>thrA){nA++;if(!found)fA++;} else if(!found)sharpA++;}
    if(doB){int found=0;for(int w=0;w<t&&!found;w++){if(w==a||w==b)continue;for(int x=w+1;x<t&&!found;x++){if(x==a||x==b)continue;unsigned R=full&~(1u<<w)&~(1u<<x);int good=1;
       for(int v=0;v<t&&good;v++){if(v==w||v==x)continue;int d=__builtin_popcount(adj[v]&R)+(v==a)+(v==b);if(d<2)good=0;}
       found=good;}}
      if(s>thrB){nB++;if(!found)fB++;} else if(!found)sharpB++;}
  }}
 printf("t=%d i=%d thrA=%d i'=%d thrB=%d | ruleA instances=%llu failures=%llu (failures at s==thr: %llu) | ruleB instances=%llu failures=%llu (at s==thr: %llu)\n",t,i,thrA,ip,thrB,nA,fA,sharpA,nB,fB,sharpB);return 0;}
