// referee: search graphs on n vertices with >= target edges and no core of an order in the forbidden list
// degree-sorted labellings (cover every isomorphism class); prune on final induced prefix (property is monotone and hereditary)
#include <stdio.h>
#include <stdlib.h>
static int n,target; static unsigned adj[14]; static int deg[14]; static unsigned fmask; static long long found=0; static int maxe=-1;
static int hascore(int p){ // any forbidden core inside vertices 0..p-1 containing vertex p-1
  unsigned top=1u<<(p-1);
  for(unsigned S=top;S<(1u<<p);S++){ int t=__builtin_popcount(S); if(!(fmask>>t&1)) continue; int ok=1;
    for(unsigned r=S;r;r&=r-1){int v=__builtin_ctz(r); if(__builtin_popcount(adj[v]&S)<2){ok=0;break;}}
    if(ok) return 1; }
  return 0; }
static void rec(int i){
  if(i==n){ int e=0; for(int a=0;a<n;a++) e+=deg[a]; e/=2; if(e>=target){found++; if(e>maxe)maxe=e;} return; }
  int rest=n-1-i; unsigned base=adj[i]; int pd=deg[i];
  for(unsigned c=0;c<(1u<<rest);c++){
    int d=pd+__builtin_popcount(c); if(i>0 && d>deg[i-1]) continue;
    int ok=1; for(int j=i+1;j<n;j++){ int dj=deg[j]+((c>>(j-i-1))&1); if(dj>d){ok=0;break;} }
    if(!ok) continue;
    int sum=0; for(int a=0;a<i;a++) sum+=deg[a]; sum+=d*(n-i); if(sum<2*target) continue;
    adj[i]=base|(c<<(i+1)); deg[i]=d; for(int j=i+1;j<n;j++) if((c>>(j-i-1))&1){adj[j]|=1u<<i;deg[j]++;}
    // induced graph on 0..i+1 is final now
    if(!(i+2<=n && hascore(i+2))) rec(i+1);
    for(int j=i+1;j<n;j++) if((c>>(j-i-1))&1){adj[j]&=~(1u<<i);deg[j]--;}
    adj[i]=base; deg[i]=pd;
  }
}
int main(int argc,char**argv){ n=atoi(argv[1]); target=atoi(argv[2]); for(int a=3;a<argc;a++) fmask|=1u<<atoi(argv[a]);
  rec(0); printf("n=%d target>=%d forbidden-mask=%u: graphs found %lld, max edges %d\n",n,target,fmask,found,maxe); return 0; }
