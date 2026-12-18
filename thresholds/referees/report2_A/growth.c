// Exhaustive test of REPORT2 section 2.4 growth lemma.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int t; int adj[12]; int pu[66],pv[66],np;
long long ngraphs=0, nfail=0, ncore=0;
static void check(int p){
    // min degree >=2
    for(int i=0;i<t;i++) if(__builtin_popcount(adj[i])<2) return;
    ncore++;
    // ok[r][a][b]
    static unsigned char ok[12][12][12]; static unsigned char core[13];
    memset(ok,0,sizeof ok); memset(core,0,sizeof core);
    for(int X=1;X<(1<<t);X++){
        int r=__builtin_popcount(X); if(r<3) continue;
        int low[3],nl=0,bad=0;
        for(int i=0;i<t&&!bad;i++) if((X>>i)&1){ if(__builtin_popcount(adj[i]&X)<2){ if(nl==2) bad=1; else low[nl++]=i; } }
        if(bad) continue;
        if(nl==0){ core[r]=1; for(int a=0;a<t;a++) if((X>>a)&1) for(int b=a;b<t;b++) if((X>>b)&1){ if(a==b|| ((adj[a]&X)&&(adj[b]&X))) ok[r][a][b]=1; } }
        else if(nl==1){ int a=low[0]; ok[r][a][a]=1; if(adj[a]&X){ for(int b=0;b<t;b++) if(b!=a&&((X>>b)&1)){ int lo=a<b?a:b,hi=a<b?b:a; ok[r][lo][hi]=1; } } }
        else { int a=low[0],b=low[1]; if((adj[a]&X)&&(adj[b]&X)) ok[r][a][b]=1; }
    }
    int fail=0;
    for(int r=3;r<=t;r++) if(!core[r]) fail=1;
    int r0 = (p<=t-3)?3:4;
    for(int r=r0;r<=t-1;r++) for(int a=0;a<t;a++) for(int b=a;b<t;b++) if(!ok[r][a][b]) fail=1;
    if(fail){ nfail++; if(nfail<5){ printf("FAIL t=%d p=%d adj:",t,p); for(int i=0;i<t;i++) printf(" %x",adj[i]); printf("\n"); } }
}
static void rec(int start,int p,int pmax){
    ngraphs++; check(p);
    if(p==pmax) return;
    for(int i=start;i<np;i++){
        adj[pu[i]]^=1<<pv[i]; adj[pv[i]]^=1<<pu[i];
        rec(i+1,p+1,pmax);
        adj[pu[i]]^=1<<pv[i]; adj[pv[i]]^=1<<pu[i];
    }
}
int main(int argc,char**argv){
    t=atoi(argv[1]); int extra=argc>2?atoi(argv[2]):0;
    np=0; for(int i=0;i<t;i++) for(int j=i+1;j<t;j++){pu[np]=i;pv[np]=j;np++;}
    for(int i=0;i<t;i++) adj[i]=((1<<t)-1)^(1<<i);
    rec(0,0,2*t-7+extra);
    printf("t=%d pmax=%d graphs=%lld cores=%lld fails=%lld\n",t,2*t-7+extra,ngraphs,ncore,nfail);
    return 0;
}
