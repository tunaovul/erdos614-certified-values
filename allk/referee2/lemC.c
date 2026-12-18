// exhaustive Lemma C check on all labelled graphs with M vertices: DFS over edges, prune on window core (monotone)
#include <stdio.h>
#include <stdlib.h>
int M,TAU,L,LO,HI; unsigned adj[16]; int eu[128],ev[128],ne; int remdeg[128][16];
long long leaves=0,cores=0,casea=0,caseb=0,casebsmall=0,viol=0; int pc[1<<14];
static int iscore(unsigned S){unsigned t=S;while(t){int b=__builtin_ctz(t);t&=t-1;if(pc[adj[b]&S]<2)return 0;}return 1;}
static int badedge(int u,int v){unsigned must=(1u<<u)|(1u<<v);unsigned full=(1u<<M)-1;unsigned rest=full&~must;
  // only vertices of degree>=2 can be in a core
  unsigned cand=0; for(int i=0;i<M;i++) if(pc[adj[i]]>=2) cand|=1u<<i; if((cand&must)!=must) return 0; rest&=cand;
  for(unsigned sub=rest;;sub=(sub-1)&rest){unsigned S=sub|must;int k=pc[S]; if(k>=LO&&k<=HI&&iscore(S))return 1; if(!sub)break;} return 0;}
static void check(){ leaves++; for(int i=0;i<M;i++) if(pc[adj[i]]<2) return; cores++;
  unsigned full=(1u<<M)-1,Q=0; for(unsigned S=7;S<=full;S++){int k=pc[S]; if(k>=3&&k<=L&&(S&~Q)&&iscore(S))Q|=S;}
  int q=pc[Q]; int e=0; for(int i=0;i<M;i++)e+=pc[adj[i]]; e/=2; int bad=0;
  if(q==0){ casea++; if(M>=6){ if(e!=M) bad=1; for(int i=0;i<M;i++) if(pc[adj[i]]!=2) bad=1; // connected?
      unsigned seen=1,fr=1; while(fr){int b=__builtin_ctz(fr);fr&=fr-1;unsigned nw=adj[b]&~seen;seen|=nw;fr|=nw;} if(seen!=full)bad=1; } }
  else { if(q<3||q>L) bad=1; if(!iscore(Q)) bad=1;
    if(M-q>=5){ caseb++; unsigned F=full&~Q; int ends=0; int n1=M-q;
      // path: degrees within F: two of degree 1, rest 2, connected
      int ef=0; for(int i=0;i<M;i++) if(F>>i&1){int d=pc[adj[i]&F]; int dq=pc[adj[i]&Q]; ef+=d; if(d==1){ends++; if(dq!=1)bad=1;} else if(d==2){ if(dq!=0)bad=1;} else bad=1;}
      if(ends!=2||ef/2!=n1-1) bad=1; int st=__builtin_ctz(F); unsigned seen=1u<<st,fr=seen; while(fr){int b=__builtin_ctz(fr);fr&=fr-1;unsigned nw=adj[b]&F&~seen;seen|=nw;fr|=nw;} if(seen!=F)bad=1;
      int eq=0; for(int i=0;i<M;i++) if(Q>>i&1) eq+=pc[adj[i]&Q]; eq/=2; if(e!=eq+M-q+1) bad=1; }
    else casebsmall++; }
  if(bad){ viol++; if(viol<=5){printf("VIOLATION M=%d tau=%d l=%d q=%d adj:",M,TAU,L,q);for(int i=0;i<M;i++)printf(" %x",adj[i]);printf("\n");} } }
static void dfs(int i){ if(i==ne){check();return;}
  // prune: vertex that can no longer reach degree 2
  for(int x=0;x<M;x++) if(pc[adj[x]]+remdeg[i][x]<2) return;
  dfs(i+1); int u=eu[i],v=ev[i]; adj[u]|=1u<<v;adj[v]|=1u<<u; if(!badedge(u,v)) dfs(i+1); adj[u]^=1u<<v;adj[v]^=1u<<u; }
int main(int c,char**a){M=atoi(a[1]);TAU=atoi(a[2]);L=c>3?atoi(a[3]):(M-TAU)/2;LO=L+1;HI=M-TAU; for(int s=0;s<(1<<M);s++)pc[s]=__builtin_popcount(s);
  ne=0;for(int i=0;i<M;i++)for(int j=i+1;j<M;j++){eu[ne]=i;ev[ne]=j;ne++;}
  for(int i=0;i<=ne;i++)for(int x=0;x<M;x++){int r=0;for(int k=i;k<ne;k++)if(eu[k]==x||ev[k]==x)r++;remdeg[i][x]=r;}
  dfs(0); printf("M=%d tau=%d l=%d window=[%d,%d]: labelled graphs w/o window core (mindeg-feasible leaves)=%lld, cores=%lld, case(a) q=0: %lld, case(b) M-q>=5: %lld, (b) M-q<5 (only q<=l checked): %lld, VIOLATIONS=%lld\n",M,TAU,L,LO,HI,leaves,cores,casea,caseb,casebsmall,viol); return 0;}
