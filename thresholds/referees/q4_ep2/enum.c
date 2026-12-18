// referee brute force: all graphs on n vertices up to isomorphism-covering labellings (degree-sorted)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n; static unsigned adj[10]; static int deg[10];
static int best[1<<10]; static int maxE[11][11][46]; static long long cnt=0, viol=0, pairs=0; static int doineq;
static int cs[1024], ce[1024], nc;
static void leaf(void){
  cnt++; int e=0; for(int i=0;i<n;i++) e+=deg[i]; e/=2;
  unsigned om=0; nc=0;
  for(unsigned S=7;S<(1u<<n);S++){ int t=__builtin_popcount(S); if(t<3) continue; int ok=1,s=0;
    for(int v=0;v<n;v++) if(S>>v&1){int d=__builtin_popcount(adj[v]&S); if(d<2){ok=0;break;} s+=d;}
    if(!ok) continue; s/=2; om|=1u<<t; cs[nc]=S; ce[nc]=s; nc++; }
  if(best[om]<e) best[om]=e;
  for(int m=4;m<=n;m++) if(!(om>>m&1)) for(int i=0;i<nc;i++){int t=__builtin_popcount(cs[i]); if(maxE[m][t][ce[i]]<e) maxE[m][t][ce[i]]=e;}
  if(doineq) for(int i=0;i<nc;i++) for(int j=0;j<nc;j++) if(i!=j && (cs[i]&cs[j])==cs[i]){ pairs++;
      if(ce[j]-ce[i] < __builtin_popcount(cs[j])-__builtin_popcount(cs[i])) viol++; }
}
static void rec(int i){
  if(i==n){leaf();return;}
  int rest=n-1-i; unsigned base=adj[i]; int pd=deg[i];
  for(unsigned c=0;c<(1u<<rest);c++){
    int d=pd+__builtin_popcount(c); if(i>0 && d>deg[i-1]) continue;
    int ok=1; for(int j=i+1;j<n;j++){ int dj=deg[j]+((c>>(j-i-1))&1); if(dj>d){ok=0;break;} }
    if(!ok) continue;
    adj[i]=base|(c<<(i+1)); deg[i]=d; for(int j=i+1;j<n;j++) if((c>>(j-i-1))&1){adj[j]|=1u<<i;deg[j]++;}
    rec(i+1);
    for(int j=i+1;j<n;j++) if((c>>(j-i-1))&1){adj[j]&=~(1u<<i);deg[j]--;}
    adj[i]=base; deg[i]=pd;
  }
}
int main(int argc,char**argv){ n=atoi(argv[1]); doineq=atoi(argv[2]);
  memset(best,-1,sizeof best); memset(maxE,-1,sizeof maxE); rec(0);
  printf("N %d graphs %lld pairs %lld viol %lld\n",n,cnt,pairs,viol);
  for(unsigned om=0;om<(1u<<(n+1));om++) if(best[om]>=0) printf("B %u %d\n",om,best[om]);
  for(int m=4;m<=n;m++) for(int t=3;t<=n;t++) for(int s=0;s<46;s++) if(maxE[m][t][s]>=0) printf("M %d %d %d %d\n",m,t,s,maxE[m][t][s]);
  return 0; }
