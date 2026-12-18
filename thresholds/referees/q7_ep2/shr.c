// Independent brute force of the shrink lemma (referee).  cc -O2 -o shr shr.c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static long Cn(long v){return v*(v-1)/2;}
static long Fmin(int i){ long best=1L<<60;
  for(int mu=0;mu<=2;mu++) for(int y=0;y<=(mu==2?2:0);y++){
    int x0=(i-mu-y+1)/2; if(i-mu-y<0) x0=0; if(x0<0)x0=0;
    for(int x=x0;x<=i-mu;x++){ long v=(long)x*(i-3)+(long)y*(i-2)-Cn(x+y); if(v<best)best=v; } }
  return best;}
static int r0(int t,long p){int i=t; while(i>=4&&Fmin(i)>p)i--; return i;}
static int t; static int adj[16];
// trueR[p] = max over graphs/marks of least r such that all sizes r..t valid
static int trueR[200]; static long cnt[200]; static long fails=0, inst=0;
static int pe[120][2]; static int np;
static void check(long p){
  for(int v=0;v<t;v++) if(__builtin_popcount(adj[v])<2) return;
  static uint32_t sz0, sz1[16], sz2[16][16];
  sz0=0; memset(sz1,0,sizeof sz1); memset(sz2,0,sizeof sz2);
  int full=(1<<t);
  for(int X=1;X<full;X++){
    int b2=0,b1=0,nb=0;
    for(int v=0;v<t;v++) if(X>>v&1){int d=__builtin_popcount(adj[v]&X); if(d<2){b2|=1<<v;nb++; if(nb>2)break; if(d<1)b1|=1<<v;}}
    if(nb>2) continue;
    uint32_t bit=1u<<__builtin_popcount(X);
    if(nb==0){ sz0|=bit; for(int a=0;a<t;a++) if(X>>a&1){ sz1[a]|=bit; for(int b=a+1;b<t;b++) if(X>>b&1) sz2[a][b]|=bit; } }
    else if(nb==1){ int v=__builtin_ctz(b2); sz1[v]|=bit; if(!b1) for(int w=0;w<t;w++) if(w!=v&&(X>>w&1)){ if(v<w) sz2[v][w]|=bit; else sz2[w][v]|=bit; } }
    else { if(!b1){ int v=__builtin_ctz(b2); int w=__builtin_ctz(b2&(b2-1)); sz2[v][w]|=bit; } }
  }
  int r=r0(t,p); int worst=3;
  #define DO(S) { inst++; int rr=t; while(rr>3 && ((S)>>(rr-1)&1)) rr--; /* rr = least r>=3 with all sizes r..t valid */ \
      if(!((S)>>t&1)) {fails++; printf("FAIL full t=%d\n",t);} if(rr>worst) worst=rr; if(rr>r){ fails++; if(fails<20){printf("FAIL t=%d p=%ld r0=%d true=%d adj:",t,p,r,rr); for(int v=0;v<t;v++)printf(" %x",adj[v]); printf("\n");} } }
  DO(sz0); for(int a=0;a<t;a++){ DO(sz1[a]); for(int b=a+1;b<t;b++) DO(sz2[a][b]); }
  if(p<200){ if(worst>trueR[p]) trueR[p]=worst; cnt[p]++; }
}
static uint64_t s=88172645463325252ULL; static uint64_t rnd(){s^=s<<13;s^=s>>7;s^=s<<17;return s;}
int main(int argc,char**argv){
  t=atoi(argv[1]); int mode=atoi(argv[2]); // mode 0 exhaustive with <=pmax missing, mode 1 random
  long pmax=atol(argv[3]); np=0; for(int a=0;a<t;a++)for(int b=a+1;b<t;b++){pe[np][0]=a;pe[np][1]=b;np++;}
  for(int p=0;p<200;p++){trueR[p]=0;cnt[p]=0;}
  if(mode==0){
    for(long j=0;j<=pmax&&j<=np;j++){
      if(j==0){ for(int v=0;v<t;v++)adj[v]=((1<<t)-1)&~(1<<v); check(0); continue; }
      uint64_t m=(1ULL<<j)-1, lim=1ULL<<np;
      while(m<lim){
        for(int v=0;v<t;v++)adj[v]=((1<<t)-1)&~(1<<v);
        uint64_t q=m; while(q){int e=__builtin_ctzll(q); q&=q-1; adj[pe[e][0]]&=~(1<<pe[e][1]); adj[pe[e][1]]&=~(1<<pe[e][0]);}
        check(j);
        uint64_t c=m&-m, r=m+c; m=(((r^m)>>2)/c)|r;
      }
    }
  } else {
    long N=atol(argv[4]); if(argc>5) s^=strtoull(argv[5],0,10)*0x9E3779B97F4A7C15ULL;
    for(long it=0;it<N;it++){
      long p=rnd()%(pmax+1);
      for(int v=0;v<t;v++)adj[v]=((1<<t)-1)&~(1<<v);
      int style=rnd()%3; long done=0; int guard=0;
      while(done<p && guard++<100000){ int a,b;
        if(style==0){a=rnd()%t;b=rnd()%t;}
        else if(style==1){ a=rnd()%((t+1)/2); b=rnd()%t; }      // concentrate missing edges on half of the vertices
        else { a=rnd()%((t+1)/2); b=rnd()%((t+1)/2); if(rnd()%3==0) b=rnd()%t; } // near-independent half
        if(a==b||!(adj[a]>>b&1)) continue;
        if(__builtin_popcount(adj[a])<=2||__builtin_popcount(adj[b])<=2) continue;
        adj[a]&=~(1<<b); adj[b]&=~(1<<a); done++; }
      check(done);
    }
  }
  if(mode==2){ long N=atol(argv[4]); s^=strtoull(argv[5],0,10)*0x9E3779B97F4A7C15ULL;
    for(long it=0;it<N;it++){ int x=1+rnd()%(t-2); // x thin vertices 0..x-1 with 2 or 3 neighbours, rest complete
      for(int v=0;v<t;v++)adj[v]=0;
      for(int a=x;a<t;a++)for(int b=a+1;b<t;b++){adj[a]|=1<<b;adj[b]|=1<<a;}
      for(int v=0;v<x;v++){ int need=2+(rnd()%4==0); int g=0; while(__builtin_popcount(adj[v])<need&&g++<1000){int w=rnd()%t; if(rnd()%4) w=x+rnd()%(t-x); if(w==v)continue; adj[v]|=1<<w;adj[w]|=1<<v;} }
      long e=0; for(int v=0;v<t;v++)e+=__builtin_popcount(adj[v]); check(Cn(t)-e/2); } }
  printf("t=%d mode=%d pmax=%ld instances=%ld failures=%ld\n",t,mode,pmax,inst,fails);
  printf(" p: count r0(t,p) trueworst\n");
  for(int p=0;p<200;p++) if(cnt[p]) printf(" %d:%ld:%d:%d",p,cnt[p],r0(t,p),trueR[p]);
  printf("\n F:"); for(int i=4;i<=24;i++)printf(" %d:%ld",i,Fmin(i)); printf("\n");
  return 0;}
