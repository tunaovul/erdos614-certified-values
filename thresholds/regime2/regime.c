// regime.c -- tools for Erdos 614 "large N" exploration (complement form).
// A core = nonempty vertex set inducing min degree >= 2.
// Modes:
//   spec  <file>                 : for each WITNESS line: degree sequence, max clique, set of core orders
//   sa n F iters seed T K [file] : simulated annealing, maximise edges s.t. no core with order in F.
//        F = "m" (single order) or "odd" / "even" / "mod:q:r1,r2.." (forbid orders == r mod q) ;
//        K = size of a frozen clique on vertices 0..K-1 (0 = none); optional init graph file (WITNESS line)
//   check n F file               : verify no forbidden core
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
typedef uint64_t u64;
#define PC(x) __builtin_popcountll(x)
static int n; static u64 adj[64]; static u64 F; // F bit j: order j forbidden
static int maxF;
static u64 rngs=88172645463325252ULL;
static inline u64 rnd(){rngs^=rngs<<13;rngs^=rngs>>7;rngs^=rngs<<17;return rngs;}
// exists core S with I subseteq S subseteq I|U and |S| in F ?
static int rec(u64 I,u64 U){
  // prune U to vertices with >=2 nbrs in I|U, check I feasible
  for(;;){
    u64 A=I|U; u64 t=U; int ch=0;
    while(t){int v=__builtin_ctzll(t);t&=t-1; if(PC(adj[v]&A)<2){U&=~(1ULL<<v);A=I|U;ch=1;}}
    if(!ch)break;
  }
  u64 A=I|U; int ci=PC(I);
  if(ci>maxF) return 0;
  int def=-1; u64 t=I;
  while(t){int v=__builtin_ctzll(t);t&=t-1; if(PC(adj[v]&A)<2) return 0; if(def<0&&PC(adj[v]&I)<2) def=v;}
  if(def<0 && ci>0 && ((F>>ci)&1)) return 1;
  // is any forbidden order reachable?  need some j in F with ci<=j<=|A|
  { int ca=PC(A); int ok=0; for(int j=ci;j<=ca&&j<=maxF;j++) if((F>>j)&1){ok=1;break;} if(!ok) return 0; }
  if(!U) return 0;
  int w;
  if(def>=0){ u64 c=adj[def]&U; if(!c) return 0; w=__builtin_ctzll(c);} else w=__builtin_ctzll(U);
  u64 b=1ULL<<w;
  if(rec(I|b,U&~b)) return 1;
  return rec(I,U&~b);
}
static int hascore(u64 must){ u64 all=(n==64)?~0ULL:((1ULL<<n)-1); return rec(must,all&~must); }
static void setF(const char*s){
  F=0;
  if(!strcmp(s,"odd")){for(int j=3;j<=n;j+=2)F|=1ULL<<j;}
  else if(!strcmp(s,"even")){for(int j=4;j<=n;j+=2)F|=1ULL<<j;}
  else if(!strncmp(s,"mod:",4)){int q;const char*p=s+4;q=atoi(p);p=strchr(p,':')+1;
    while(*p){int r=atoi(p);for(int j=3;j<=n;j++)if(j%q==r)F|=1ULL<<j;p=strchr(p,',');if(!p)break;p++;}}
  else F=1ULL<<atoi(s);
  maxF=0;for(int j=0;j<64;j++)if((F>>j)&1)maxF=j;
}
static int readgraph(FILE*f){ // parse one line with tokens a-b ; n from "n=" if present
  static char line[1<<16]; if(!fgets(line,sizeof line,f)) return 0;
  memset(adj,0,sizeof adj); char*p=strstr(line,"n="); int nn=0; if(p) nn=atoi(p+2);
  p=strchr(line,':'); if(!p)p=line; int mx=-1;
  for(char*tok=strtok(p," :\n");tok;tok=strtok(NULL," \n")){int a,b; if(sscanf(tok,"%d-%d",&a,&b)==2){adj[a]|=1ULL<<b;adj[b]|=1ULL<<a;if(a>mx)mx=a;if(b>mx)mx=b;}}
  n=nn?nn:mx+1; return 1;
}
static int edges(){int e=0;for(int i=0;i<n;i++)e+=PC(adj[i]);return e/2;}
static int maxclq(u64 R,u64 P){ if(!P) return PC(R); int best=PC(R); u64 t=P; while(t){int v=__builtin_ctzll(t);t&=t-1; if(PC(R)+PC(P)<=best)break; int c=maxclq(R|(1ULL<<v),P&adj[v]); if(c>best)best=c; P&=~(1ULL<<v);} return best;}
static void printg(const char*tag){printf("%s n=%d edges=%d :",tag,n,edges());for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if((adj[i]>>j)&1)printf(" %d-%d",i,j);printf("\n");}
int main(int argc,char**argv){
  if(argc<2) return 1;
  if(!strcmp(argv[1],"spec")){
    FILE*f=fopen(argv[2],"r"); while(readgraph(f)){
      printf("n=%d e=%d deg:",n,edges()); int d[64]; for(int i=0;i<n;i++)d[i]=PC(adj[i]);
      for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(d[j]>d[i]){int t=d[i];d[i]=d[j];d[j]=t;}
      for(int i=0;i<n;i++)printf(" %d",d[i]);
      printf(" | maxclique=%d | core orders:",maxclq(0,(1ULL<<n)-1));
      for(int j=3;j<=n;j++){F=1ULL<<j;maxF=j;if(hascore(0))printf(" %d",j);} printf("\n");
    } return 0; }
  if(!strcmp(argv[1],"check")){
    n=atoi(argv[2]); FILE*f=fopen(argv[4],"r"); while(readgraph(f)){ n=atoi(argv[2]); setF(argv[3]); printf("n=%d e=%d forbidden-core:%s\n",n,edges(),hascore(0)?"YES(BAD)":"none(OK)");} return 0; }
  if(!strcmp(argv[1],"sa")){
    n=atoi(argv[2]); setF(argv[3]); long iters=atol(argv[4]); rngs^=(u64)atol(argv[5])*0x9E3779B97F4A7C15ULL; for(int i=0;i<20;i++)rnd();
    double T=atof(argv[6]); int K=atoi(argv[7]);
    if(argc>8){FILE*f=fopen(argv[8],"r"); int nn=n; readgraph(f); n=nn; fclose(f);} else { memset(adj,0,sizeof adj); for(int i=0;i<K;i++)for(int j=0;j<K;j++)if(i!=j)adj[i]|=1ULL<<j; }
    if(hascore(0)){fprintf(stderr,"initial graph has forbidden core\n");return 2;}
    int e=edges(),best=e; u64 bestadj[64]; memcpy(bestadj,adj,sizeof adj);
    for(long it=0;it<iters;it++){
      int u=rnd()%n,v=rnd()%n; if(u==v)continue; if(u<K&&v<K)continue;
      if((adj[u]>>v)&1){ if((rnd()%1000000)<1e6*exp(-1.0/T)){adj[u]&=~(1ULL<<v);adj[v]&=~(1ULL<<u);e--;} }
      else { adj[u]|=1ULL<<v;adj[v]|=1ULL<<u; if(hascore((1ULL<<u)|(1ULL<<v))){adj[u]&=~(1ULL<<v);adj[v]&=~(1ULL<<u);} else {e++; if(e>best){best=e;memcpy(bestadj,adj,sizeof adj);} } }
    }
    memcpy(adj,bestadj,sizeof adj); if(hascore(0)){printf("BUG\n");return 3;}
    printg("WITNESS"); return 0; }
  return 1;
}
