// Independent enumeration for REPORT2 section 8.
// Usage: sig8 t s  -> enumerates ALL labelled graphs on t vertices (t<=8) with exactly s edges,
// min degree >= 2 and nondecreasing degree sequence along the labels (every graph is isomorphic to one).
// For each: I = set of core orders (bitmask), full6/full7 = whether every unordered pair of marks
// (repetition allowed) is supported by some 6-set / 7-set in the sense of section 8:
//   pair {a,b}, a!=b: a,b in X, every other vertex of X has >=2 nbrs in X, a and b have >=1 nbr in X
//   pair {a,a}: a in X, every other vertex of X has >=2 nbrs in X.
// Prints distinct signatures (I,full6,full7) with multiplicities.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int t,s; unsigned adj[8]; int eu[28],ev[28],ne=0;
long long total=0; long long sigcount[1<<11];
static void profile(void){
  int I=0; unsigned char sup[9][8][8]; memset(sup,0,sizeof sup);
  for(unsigned X=1;X<(1u<<t);X++){ int n=__builtin_popcount(X); if(n<3)continue;
    int deg[8],isin[8],core=1;
    for(int v=0;v<t;v++){isin[v]=X>>v&1; deg[v]=isin[v]?__builtin_popcount(adj[v]&X):0; if(isin[v]&&deg[v]<2)core=0;}
    if(core)I|=1<<n;
    if(n!=6&&n!=7)continue;
    for(int a=0;a<t;a++)if(isin[a])for(int b=a;b<t;b++)if(isin[b]){
      int ok=1;
      for(int v=0;v<t&&ok;v++)if(isin[v]){ if(v==a||v==b){ if(a!=b&&deg[v]<1)ok=0; } else if(deg[v]<2)ok=0; }
      if(ok)sup[n][a][b]=1; }
  }
  int f6=1,f7=1;
  for(int a=0;a<t;a++)for(int b=a;b<t;b++){ if(!sup[6][a][b])f6=0; if(!sup[7][a][b])f7=0; }
  sigcount[(I<<2)|(f6<<1)|f7]++; total++;
}
static void rec(int idx,int cnt){
  if(cnt==s){ int prev=2; for(int v=0;v<t;v++){int d=__builtin_popcount(adj[v]); if(d<prev)return; prev=d;} profile(); return; }
  if(ne-idx<s-cnt)return;
  int a=eu[idx],b=ev[idx];
  adj[a]|=1u<<b; adj[b]|=1u<<a; rec(idx+1,cnt+1); adj[a]&=~(1u<<b); adj[b]&=~(1u<<a);
  rec(idx+1,cnt);
}
int main(int argc,char**argv){ t=atoi(argv[1]); s=atoi(argv[2]);
  for(int i=0;i<t;i++)for(int j=i+1;j<t;j++){eu[ne]=i;ev[ne]=j;ne++;}
  rec(0,0);
  for(int g=0;g<(1<<11);g++)if(sigcount[g])printf("%d %d %d %d %d %lld\n",t,s,g>>2,(g>>1)&1,g&1,sigcount[g]);
  fprintf(stderr,"t=%d s=%d labelled sorted-degree graphs: %lld\n",t,s,total);
  return 0; }
