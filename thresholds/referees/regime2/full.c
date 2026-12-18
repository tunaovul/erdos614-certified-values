// Exhaustive labelled check of Theorem T and Corollary T1 for all graphs on n vertices (n<=7).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define PC __builtin_popcount
int n; unsigned adj[16];
int girth(){int best=99;for(int s=0;s<n;s++){int d[16],par[16],q[16],h=0,t=0;for(int i=0;i<n;i++)d[i]=-1;d[s]=0;par[s]=-1;q[t++]=s;
 while(h<t){int u=q[h++];for(int v=0;v<n;v++)if((adj[u]>>v)&1){if(d[v]<0){d[v]=d[u]+1;par[v]=u;q[t++]=v;}else if(par[u]!=v){int c=d[u]+d[v]+1;if(c<best)best=c;}}}}
 return best;}
int main(int argc,char**argv){n=atoi(argv[1]);int E=n*(n-1)/2;int eu[64],ev[64],k=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){eu[k]=i;ev[k]=j;k++;}
 long cnt=0,ntight=0;int maxe[16];long nmax[16];int maxeven=-1,maxodd=-1;int maxq[16];for(int i=0;i<16;i++){maxe[i]=-1;nmax[i]=0;maxq[i]=-1;}
 long bad=0;
 for(unsigned long g=0;g<(1UL<<E);g++){memset(adj,0,sizeof adj);int e=0;for(int i=0;i<E;i++)if((g>>i)&1){adj[eu[i]]|=1u<<ev[i];adj[ev[i]]|=1u<<eu[i];e++;}
  unsigned orders=0;int tight1=1,tight2=1;
  for(unsigned B=1;B<(1u<<n);B++){int ok=1;for(int v=0;v<n&&ok;v++)if((B>>v)&1)if(PC(adj[v]&B)<2)ok=0;if(!ok)continue;
   orders|=1u<<PC(B);
   for(int w=0;w<n;w++){ if(!((B>>w)&1)){ if(PC(adj[w]&B)>=2)tight1=0;}
     else { // def 2: w in B, all nbrs of w inside B have degree>=3 inside B
       int all=1;for(int x=0;x<n;x++)if(((adj[w]&B)>>x)&1)if(PC(adj[x]&B)<3)all=0; if(all)tight2=0; } } }
  cnt++;
  if(tight1!=tight2){bad++;printf("EQUIV FAIL g=%lu\n",g);}
  int gi=girth();
  if(tight1){ntight++; if(gi<99){ if(2*e>3*n-gi){bad++;printf("T FAIL g=%lu e=%d girth=%d\n",g,e,gi);} if(e>maxe[gi]){maxe[gi]=e;nmax[gi]=0;} if(e==maxe[gi])nmax[gi]++; } }
  else { // not tight => consecutive core orders
    if(!(orders&(orders>>1))){bad++;printf("SWITCH FAIL\n");} }
  if(2*e>3*(n-1) && tight1){bad++;printf("COR FAIL\n");}
  if(orders){ // residue classes
   for(int q=2;q<=n;q++){int r=-1,one=1;for(int j=1;j<=n;j++)if((orders>>j)&1){if(r<0)r=j%q;else if(j%q!=r)one=0;}
     if(one){ if(!tight1){bad++;printf("RES=>TIGHT FAIL\n");} if(q>=3&&q*e>(q+1)*n){bad++;printf("Q FAIL q=%d e=%d\n",q,e);} if(2*e>3*(n-1)){bad++;printf("Q2 FAIL\n");}
       if(e>maxq[q])maxq[q]=e;
       if(q==2){ if(r==0){ if(e>maxeven)maxeven=e; int bd=(n%2==0)?(3*n-4)/2:(3*n-5)/2; if(e>bd){bad++;printf("EVEN FAIL e=%d\n",e);} } else { if(e>maxodd)maxodd=e; } } } } }
 }
 printf("n=%d graphs=%ld tight=%ld violations=%ld\n",n,cnt,ntight,bad);
 for(int gi=3;gi<=n;gi++)if(maxe[gi]>=0)printf("  girth %d: max tight e=%d (labelled count %ld)  bound floor((3n-g)/2)=%d\n",gi,maxe[gi],nmax[gi],(3*n-gi)/2);
 printf("  all-even max=%d bound=%d ; all-odd max=%d bound=%d\n",maxeven,(n%2==0)?(3*n-4)/2:(3*n-5)/2,maxodd,3*(n-1)/2);
 for(int q=3;q<=n;q++)printf("  q=%d: max e=%d bound floor((1+1/q)n)=%d\n",q,maxq[q],(q+1)*n/q);
}
