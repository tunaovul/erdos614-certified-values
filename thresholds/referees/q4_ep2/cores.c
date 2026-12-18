// all (order, edges) of cores of H = K_c + outside graph U (N vertices), outside vertex i attached to clique vertex att[i] (or -1)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(){ int N,c,na; if(scanf("%d %d %d",&N,&c,&na)!=3) return 1; static uint64_t adj[40]; int att[40];
  for(int i=0;i<N;i++){ unsigned long long a; scanf("%llu %d",&a,&att[i]); adj[i]=a; }
  static char seen[80][800]; 
  for(uint64_t O=0;O<(1ULL<<N);O++){ int need=0, bad=0, eo=0; int cntA[3]={0,0,0};
    uint64_t r=O; while(r){ int i=__builtin_ctzll(r); r&=r-1; int d=__builtin_popcountll(adj[i]&O); eo+=d;
      if(att[i]>=0) cntA[att[i]]++;
      if(d>=2) continue; if(d==0||att[i]<0){bad=1;break;} need|=1<<att[i]; }
    if(bad) continue; eo/=2; int no=__builtin_popcountll(O);
    for(int A=0;A<(1<<na);A++){ if((A&need)!=need) continue; int sa=__builtin_popcount(A); int cross=0; for(int a=0;a<na;a++) if(A>>a&1) cross+=cntA[a];
      for(int j=0;j<=c-na;j++){ int q=sa+j; if(no+q<3) continue; int ok=1;
        if(j>0 && q-1<2) ok=0;
        for(int a=0;a<na&&ok;a++) if(A>>a&1) if(q-1+cntA[a]<2) ok=0;
        if(!ok) continue; seen[no+q][eo+q*(q-1)/2+cross]=1; } } }
  for(int t=3;t<80;t++) for(int s=0;s<800;s++) if(seen[t][s]) printf("%d %d\n",t,s);
  return 0; }
