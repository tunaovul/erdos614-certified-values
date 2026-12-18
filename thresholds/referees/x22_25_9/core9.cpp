// own check: does a graph contain an induced 9-set of min degree >=2?  recursive choice (smallest vertex first), full enumeration, no pruning except the count.
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <cstdlib>
static uint32_t a[32]; static int n; static long cnt;
static bool rec(int from,int left,uint32_t S){ if(!left){cnt++; for(uint32_t t=S;t;t&=t-1) if(__builtin_popcount(a[__builtin_ctz(t)]&S)<2) return false; return true;}
  for(int v=from; v<=n-left; v++) if(rec(v+1,left-1,S|1u<<v)) return true; return false; }
int main(int c,char**v){ int tail=c>1?atoi(v[1]):0; int e; long tot=0,bad=0,totf=0,badf=0; bool verbose=c>2;
  while(scanf("%d %d",&n,&e)==2){ memset(a,0,sizeof a); int m=0; for(int i=0;i<e;i++){int x,y; if(scanf("%d-%d",&x,&y)!=2||x==y||x>=n||y>=n)return 1; if(!(a[x]>>y&1))m++; a[x]|=1u<<y;a[y]|=1u<<x;} if(m!=e)return 2;
    int fl=0,id; if(tail){scanf("%d",&fl);scanf("%d",&id);} cnt=0; bool b=rec(0,9,0); tot++; bad+=b; if(fl){totf++;badf+=b;} if(verbose)printf("n=%d e=%d %s subsets=%ld\n",n,e,b?"HAS 9-core":"no 9-core",cnt); else if(!b)printf("9-CORE-FREE line %ld flag %d\n",tot,fl); }
  printf("total %ld with 9-core %ld ; z off all 7-cycles: %ld with 9-core %ld\n",tot,bad,totf,badf); }
