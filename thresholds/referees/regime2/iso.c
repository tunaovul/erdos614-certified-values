// Tight graphs are closed under vertex deletion: build all tight graphs on n vertices from those on n-1
// by adding a vertex with every neighbourhood. Dedupe by an (imperfect but sound) relabelling: duplicates may
// survive, no isomorphism class is lost.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u64;
#define PC __builtin_popcount
static int n; static unsigned adj[16];
static int girthf(){int best=99;for(int s=0;s<n;s++){int d[16],par[16],q[16],h=0,t=0;for(int i=0;i<n;i++)d[i]=-1;d[s]=0;par[s]=-1;q[t++]=s;
 while(h<t){int u=q[h++];for(int v=0;v<n;v++)if((adj[u]>>v)&1){if(d[v]<0){d[v]=d[u]+1;par[v]=u;q[t++]=v;}else if(par[u]!=v){int c=d[u]+d[v]+1;if(c<best)best=c;}}}}
 return best;}
static u64 enc(const int*p){ // p[i]=new label of old i
 u64 k=0;int b=0;unsigned a2[16];memset(a2,0,sizeof a2);for(int i=0;i<n;i++)for(int j=0;j<n;j++)if((adj[i]>>j)&1)a2[p[i]]|=1u<<p[j];
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){if((a2[i]>>j)&1)k|=1ULL<<b;b++;}return k;}
static u64 canon(){
 u64 h[16];for(int i=0;i<n;i++)h[i]=PC(adj[i]);
 for(int r=0;r<4;r++){u64 h2[16];for(int i=0;i<n;i++){u64 s=h[i]*1000003ULL+7,x=0,pr=1;for(int j=0;j<n;j++)if((adj[i]>>j)&1){u64 t=h[j]*0x9E3779B97F4A7C15ULL;t^=t>>29;s+=t*t|1;x^=t;}h2[i]=s*31+x;}memcpy(h,h2,sizeof h2);}
 int ord[16];for(int i=0;i<n;i++)ord[i]=i;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(h[ord[j]]<h[ord[i]]){int t=ord[i];ord[i]=ord[j];ord[j]=t;}
 // groups of ties
 long prod=1;int gs[16],ng=0;for(int i=0;i<n;){int j=i;while(j<n&&h[ord[j]]==h[ord[i]])j++;gs[ng++]=j-i;for(int k=2;k<=j-i;k++){prod*=k;if(prod>20000)break;}i=j;}
 int p[16];
 if(prod>20000){for(int i=0;i<n;i++)p[ord[i]]=i;return enc(p);}
 // iterate all permutations within groups (simple recursive via next_permutation per group)
 int cur[16];for(int i=0;i<n;i++)cur[i]=ord[i];u64 best=~0ULL;
 int idx[16];for(int i=0;i<n;i++)idx[i]=i; // idx within group positions; do odometer of next_permutation
 int st[16],pos=0;for(int g=0;g<ng;g++){st[g]=pos;pos+=gs[g];}
 int perm[16];for(int i=0;i<n;i++)perm[i]=i;
 for(;;){for(int i=0;i<n;i++)p[ord[perm[i]]]=i;u64 k=enc(p);if(k<best)best=k;
  int g=0;for(;g<ng;g++){int*a=perm+st[g];int m=gs[g];int i=m-2;while(i>=0&&a[i]>a[i+1])i--;if(i<0){for(int x=0,y=m-1;x<y;x++,y--){int t=a[x];a[x]=a[y];a[y]=t;}continue;}
    int j=m-1;while(a[j]<a[i])j--;int t=a[i];a[i]=a[j];a[j]=t;for(int x=i+1,y=m-1;x<y;x++,y--){t=a[x];a[x]=a[y];a[y]=t;}break;}
  if(g==ng)break;}
 return best;}
static void dec(u64 k,int nn){memset(adj,0,sizeof adj);int b=0;for(int i=0;i<nn;i++)for(int j=i+1;j<nn;j++){if((k>>b)&1){adj[i]|=1u<<j;adj[j]|=1u<<i;}b++;}}
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){int N=atoi(argv[1]);
 u64*L=malloc(8);L[0]=0;long nl=1; // n=1
 for(int nn=2;nn<=N;nn++){long cap=1<<20,m=0;u64*M=malloc(cap*8);
  for(long t=0;t<nl;t++){dec(L[t],nn-1);n=nn-1;unsigned old[16];memcpy(old,adj,sizeof old);
   // cores of H
   static unsigned cores[1<<15];int nc=0;for(unsigned B=1;B<(1u<<n);B++){int ok=1;for(int v=0;v<n&&ok;v++)if((B>>v)&1)if(PC(old[v]&B)<2)ok=0;if(ok)cores[nc++]=B;}
   for(unsigned Nb=0;Nb<(1u<<(nn-1));Nb++){int ok=1;for(int c=0;c<nc&&ok;c++)if(PC(Nb&cores[c])>=2)ok=0;if(!ok)continue;
    n=nn;memcpy(adj,old,sizeof old);adj[nn-1]=Nb;for(int v=0;v<nn-1;v++)if((Nb>>v)&1)adj[v]|=1u<<(nn-1);
    // cores containing x
    unsigned x=1u<<(nn-1);
    for(unsigned Bp=0;Bp<x&&ok;Bp++){unsigned B=Bp|x;if(PC(Nb&B)<2)continue;int c=1;for(int v=0;v<n&&c;v++)if((B>>v)&1)if(PC(adj[v]&B)<2)c=0;if(!c)continue;
      for(int w=0;w<n;w++)if(!((B>>w)&1)&&PC(adj[w]&B)>=2){ok=0;break;}}
    if(!ok)continue;
    if(m==cap){cap*=2;M=realloc(M,cap*8);}M[m++]=canon();
    if(m==cap){qsort(M,m,8,cmp);long u=0;for(long i=0;i<m;i++)if(i==0||M[i]!=M[i-1])M[u++]=M[i];m=u;if(m>cap/2){cap*=2;M=realloc(M,cap*8);}}
   }}
  qsort(M,m,8,cmp);long u=0;for(long i=0;i<m;i++)if(i==0||M[i]!=M[i-1])M[u++]=M[i];m=u;free(L);L=M;nl=m;
  // statistics
  n=nn;int maxe[16];long cnt[16];for(int i=0;i<16;i++){maxe[i]=-1;cnt[i]=0;}int me=-1,mo=-1,maxq[16];for(int i=0;i<16;i++)maxq[i]=-1;long bad=0;int tot=-1;
  for(long t=0;t<nl;t++){dec(L[t],nn);int e=0;for(int i=0;i<n;i++)e+=PC(adj[i]);e/=2;int g=girthf();if(e>tot)tot=e;
   if(g<99){if(2*e>3*n-g){bad++;}if(e>maxe[g]){maxe[g]=e;cnt[g]=0;}if(e==maxe[g])cnt[g]++;}
   unsigned orders=0;for(unsigned B=1;B<(1u<<n);B++){int ok=1;for(int v=0;v<n&&ok;v++)if((B>>v)&1)if(PC(adj[v]&B)<2)ok=0;if(ok)orders|=1u<<PC(B);}
   if(orders)for(int q=2;q<=n;q++){int r=-1,one=1;for(int j=1;j<=n;j++)if((orders>>j)&1){if(r<0)r=j%q;else if(j%q!=r)one=0;}
     if(one){if(e>maxq[q])maxq[q]=e;if(q>=3&&q*e>(q+1)*n)bad++;if(q==2){if(r==0){if(e>me)me=e;}else if(e>mo)mo=e;}}}
  }
  printf("n=%d tight graphs (>= iso classes, dups possible)=%ld  max tight e=%d  violations=%ld\n",nn,nl,tot,bad);
  for(int g=3;g<=nn;g++)if(maxe[g]>=0)printf("   girth %d: max e=%d (x%ld) bound=%d%s\n",g,maxe[g],cnt[g],(3*nn-g)/2,maxe[g]==(3*nn-g)/2?"":"  [not attained]");
  printf("   all-even max=%d bound=%d ; all-odd max=%d bound=%d ;",me,(nn%2==0)?(3*nn-4)/2:(3*nn-5)/2,mo,3*(nn-1)/2);
  for(int q=3;q<=nn&&q<=6;q++)printf(" q=%d:%d<=%d",q,maxq[q],(q+1)*nn/q);printf("\n");fflush(stdout);
 }}
