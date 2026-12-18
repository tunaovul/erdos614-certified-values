// Brute force of REPORT2 section 2.4 lemma for t = argv[1]:
// every core S on t vertices missing p <= 2t-7 edges: for all marks a<=b and 4<=r<=t-1 (r>=3 if p<=t-3)
// there is an r-set X containing a,b with unmarked vertices of degree>=2 in X and (a!=b) marks of degree>=1;
// also cores of all orders 3..t.
#include <stdio.h>
#include <stdlib.h>
int t,E,eu[40],ev[40]; long long ngraphs=0,fails=0;
unsigned subs[10][300]; int nsub[10];
static void check(unsigned long long miss,int p){
  unsigned adj[8]; unsigned full=(1u<<t)-1; for(int v=0;v<t;v++)adj[v]=full&~(1u<<v);
  unsigned long long r=miss; while(r){int i=__builtin_ctzll(r);r&=r-1;adj[eu[i]]&=~(1u<<ev[i]);adj[ev[i]]&=~(1u<<eu[i]);}
  for(int v=0;v<t;v++)if(__builtin_popcount(adj[v])<2)return;
  ngraphs++;
  for(int n=3;n<=t;n++){int ok=0;for(int i=0;i<nsub[n]&&!ok;i++){unsigned X=subs[n][i];int c=1;for(int v=0;v<t;v++)if(X>>v&1)if(__builtin_popcount(adj[v]&X)<2){c=0;break;}ok=c;} if(!ok){fails++;printf("no core of order %d miss=%llx\n",n,miss);}}
  int rmin=(p<=t-3)?3:4;
  for(int a=0;a<t;a++)for(int b=a;b<t;b++)for(int n=rmin;n<=t-1;n++){
    int ok=0;
    for(int i=0;i<nsub[n]&&!ok;i++){unsigned X=subs[n][i]; if(!(X>>a&1)||!(X>>b&1))continue; int c=1;
      for(int v=0;v<t&&c;v++)if(X>>v&1){int d=__builtin_popcount(adj[v]&X); if(v==a||v==b){if(a!=b&&d<1)c=0;}else if(d<2)c=0;}
      ok=c;}
    if(!ok){fails++; if(fails<10)printf("FAIL t=%d p=%d a=%d b=%d r=%d miss=%llx\n",t,p,a,b,n,miss);}
  }
}
static void rec(int idx,int p,unsigned long long miss){ check(miss,p); if(p==2*t-7)return; for(int i=idx;i<E;i++)rec(i+1,p+1,miss|(1ULL<<i)); }
int main(int argc,char**argv){t=atoi(argv[1]);E=0;for(int i=0;i<t;i++)for(int j=i+1;j<t;j++){eu[E]=i;ev[E]=j;E++;}
 for(unsigned X=0;X<(1u<<t);X++)subs[__builtin_popcount(X)][nsub[__builtin_popcount(X)]++]=X;
 rec(0,0,0); printf("t=%d: cores with p<=2t-7 checked: %lld, failures: %lld\n",t,ngraphs,fails); return 0;}
