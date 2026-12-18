#include <stdio.h>
int main(){
  for(int v=3;v<=7;v++){
    int ne=v*(v-1)/2; int best[9]; for(int r=0;r<9;r++) best[r]=-1;
    int pu[21],pv[21],k=0; for(int i=0;i<v;i++)for(int j=i+1;j<v;j++){pu[k]=i;pv[k]=j;k++;}
    for(unsigned G=0;G<(1u<<ne);G++){
      int adj[7]={0}; for(int e=0;e<ne;e++) if((G>>e)&1){adj[pu[e]]|=1<<pv[e];adj[pv[e]]|=1<<pu[e];}
      int has=0;
      for(int X=7;X<(1<<v);X++){ int r=__builtin_popcount(X); if(r<3||((has>>r)&1)) continue; int ok=1;
        for(int i=0;i<v&&ok;i++) if(((X>>i)&1)&&__builtin_popcount(adj[i]&X)<2) ok=0;
        if(ok) has|=1<<r; }
      int e=__builtin_popcount(G);
      for(int r=3;r<=v+1&&r<9;r++) if(!((has>>r)&1)&&e>best[r]) best[r]=e;
    }
    printf("v=%d:",v); for(int r=3;r<=v&&r<9;r++) printf(" X(%d,%d)=%d",v,r,best[r]); printf("\n");
  }
}
