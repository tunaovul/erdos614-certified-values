/* verify9.c: read graphs "n e  u-v u-v ..." one per line on stdin; for each, check by brute force over all
   C(n,9) subsets that no 9-set induces minimum degree >= 2.  Prints OK/BAD per line. Independent of class.c. */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
int main(void){ int n,e,ln=0;
  while(scanf("%d %d",&n,&e)==2){ uint32_t A[32]; memset(A,0,sizeof A); int cnt=0; ln++;
    for(int i=0;i<e;i++){int a,b; if(scanf("%d-%d",&a,&b)!=2||a==b||a>=n||b>=n||a<0||b<0){printf("PARSE\n");return 1;}
      if(!(A[a]>>b&1))cnt++; A[a]|=1u<<b; A[b]|=1u<<a;}
    if(cnt!=e){printf("line %d: MULTI\n",ln);continue;}
    uint32_t S=(1u<<9)-1, full=(1u<<n)-1; long tested=0; int bad=0;
    while(S<=full){ tested++; uint32_t t=S; int ok=1;
      while(t){int v=__builtin_ctz(t); t&=t-1; if(__builtin_popcount(A[v]&S)<2){ok=0;break;}}
      if(ok){bad=1;break;}
      uint32_t c=S&-S,r=S+c; S=(((r^S)>>2)/c)|r; }
    printf("line %d: n=%d e=%d %s (%ld subsets)\n",ln,n,e,bad?"BAD has 9-core":"OK no 9-core",tested); }
  return 0; }
