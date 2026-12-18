// Referee generator (written from the definitions; no code shared with class.c or indep*.cpp).
// gen n E mode...   enumerates, up to isomorphism, all graphs on n vertices with >= E edges in a hereditary class:
//   girth G            : no cycle shorter than G
//   cores MASK c7 c8   : no core of order i for i in MASK (bits), 7-cores <= c7 edges, 8-cores <= c8 edges (99 = no cap)
// Only pruning: deleting a minimum degree vertex from a j-vertex graph with >= L edges leaves >= L - floor(2L/j) (monotone in L).
// last argument "out FILE": write all graphs of the last level.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <array>
#include <vector>
#include <map>
#include <unordered_set>
#include <atomic>
#include <numeric>
#include <algorithm>
#include <string>
#include <thread>
#include <mutex>
using namespace std;
typedef uint32_t u32; typedef uint64_t u64; typedef array<u64,5> Key;
static inline int pc(u32 x){return __builtin_popcount(x);} static inline int lo(u32 x){return __builtin_ctz(x);}
struct KH{ size_t operator()(const Key&k)const{ u64 h=1469598103934665603ULL; for(u64 w:k){ h=(h^w)*0x9FB21C651E98DF25ULL; h^=h>>28; } return h; } };
struct Canon{ int n; const u32*a; Key best; bool have;
  // ordered partition as vector of masks; refine by vector of neighbour counts towards every cell, until stable
  static void refine(const u32*a, vector<u32>&P){
    bool ch=true;
    while(ch){ ch=false;
      for(size_t w=0; w<P.size() && !ch; w++){ u32 W=P[w]; vector<u32> Q; Q.reserve(P.size()+4);
        for(u32 X:P){ if(!(X&(X-1))){Q.push_back(X);continue;}
          u32 b[26]; int mx=-1; memset(b,0,sizeof b);
          for(u32 t=X;t;t&=t-1){int v=lo(t);int c=pc(a[v]&W); b[c]|=1u<<v; mx=max(mx,c);}
          for(int c=mx;c>=0;c--) if(b[c]) Q.push_back(b[c]); }
        if(Q.size()!=P.size()){P.swap(Q); ch=true;} } } }
  void rec(vector<u32> P){ refine(a,P);
    if((int)P.size()==n){ int pos[32]; for(int i=0;i<n;i++) pos[lo(P[i])]=i; Key k{}; 
      for(int v=0;v<n;v++) for(u32 t=a[v]&((1u<<v)-1);t;t&=t-1){ int x=pos[v],y=pos[lo(t)]; if(x<y)swap(x,y); int b=x*(x-1)/2+y; k[b>>6]|=1ULL<<(b&63);} 
      if(!have||best<k){best=k;have=true;} return; }
    size_t c=0; int sz=-1; for(size_t i=0;i<P.size();i++) if(pc(P[i])>1 && pc(P[i])>sz){sz=pc(P[i]);c=i;}   // first largest cell
    u32 done=0;
    for(u32 t=P[c];t;t&=t-1){ int v=lo(t); bool tw=false; for(u32 s=done;s;s&=s-1){int u=lo(s); if((a[u]&~(1u<<v))==(a[v]&~(1u<<u))){tw=true;break;}}
      if(tw)continue; done|=1u<<v; vector<u32>Q(P.begin(),P.begin()+c); Q.push_back(1u<<v); Q.push_back(P[c]&~(1u<<v)); Q.insert(Q.end(),P.begin()+c+1,P.end()); rec(Q);} }
  Key run(const u32*A,int N){ a=A;n=N;have=false; rec({(N==32?~0u:(1u<<N)-1)}); return best; } };
static void dec(const Key&k,int n,u32*a){ for(int i=0;i<n;i++)a[i]=0; for(int x=1;x<n;x++)for(int y=0;y<x;y++){int b=x*(x-1)/2+y; if(k[b>>6]>>(b&63)&1){a[x]|=1u<<y;a[y]|=1u<<x;}} }
static int girth=0; static u32 mask=0; static int cap7=99,cap8=99;
struct Shard{ mutex m; unordered_set<Key,KH> s; }; static const int NS=256; static Shard sh[NS];
struct Bad{u32 D,T;int y;};
static void extend(const Key&k,int j,int Lnext){
  u32 a[32]; dec(k,j,a); int deg[32],e=0,dl=99; for(int v=0;v<j;v++){deg[v]=pc(a[v]);e+=deg[v];dl=min(dl,deg[v]);} e/=2;
  if(e+dl+1<Lnext) return;
  int dmax=min(dl+1,j);
  vector<Bad> bads[7]; u32 dist5[32]; u32 full=(1u<<j)-1;
  if(girth){ for(int v=0;v<j;v++){ u32 r=1u<<v,f=r; for(int s=0;s<girth-3;s++){u32 g=0; for(u32 t=f;t;t&=t-1)g|=a[lo(t)]; f=g&~r; r|=g;} dist5[v]=r; } } // vertices at distance <= girth-3
  else for(int sz=3;sz<=9;sz++){ bool forb=mask>>sz&1; int cp=forb?-1:(sz==7?cap7:sz==8?cap8:99); if(cp==99||j<sz-1)continue;
    int q=sz-1; u32 T=(1u<<q)-1;
    while(T<=full){ u32 D=0;int es=0;bool ok=true; for(u32 t=T;t;t&=t-1){int v=lo(t),c=pc(a[v]&T); if(!c){ok=false;break;} if(c==1)D|=1u<<v; es+=c;}
      if(ok&&pc(D)<=dmax){ es/=2; int nd=pc(D);  // new vertex x with |N(x) cap T| = y >= 2, D subset N : core with es+y edges
        int ym=cp<0?2:max(2,cp-es+1); // smallest |N cap T| that gives a forbidden core
        if(ym<=dmax){ if(nd<=6) bads[nd].push_back({D,T,ym}); else {printf("nd\n");exit(1);} } }
      u32 c=T&-T,r=T+c; T=(((r^T)>>2)/c)|r; } }
  Canon C;
  for(int d=0;d<=dmax;d++){ if(e+d<Lnext)continue; u32 must=0,may=0;bool ok=true;
    for(int v=0;v<j;v++){ if(deg[v]<d-1)ok=false; else if(deg[v]==d-1)must|=1u<<v; else may|=1u<<v; }
    if(!ok||pc(must)>d)continue; vector<int> M; for(u32 t=may;t;t&=t-1)M.push_back(lo(t)); int r=d-pc(must); if((int)M.size()<r)continue;
    // iterate r-subsets of M
    vector<int> ix(r); iota(ix.begin(),ix.end(),0);
    while(true){ u32 Nb=must; for(int i:ix)Nb|=1u<<M[i];
      bool bad=false;
      if(girth){ for(u32 t=Nb;t&&!bad;t&=t-1){int v=lo(t); if(dist5[v]&Nb&~(1u<<v))bad=true;} }
      else if(d>=2) for(int q=0;q<=d&&!bad;q++) for(const Bad&b:bads[q]) if(!(b.D&~Nb)&&pc(Nb&b.T)>=b.y){bad=true;break;}
      if(!bad){ u32 c[32]; memcpy(c,a,sizeof(u32)*j); c[j]=Nb; for(u32 t=Nb;t;t&=t-1)c[lo(t)]|=1u<<j; Key kk=C.run(c,j+1); Shard&S=sh[KH()(kk)%NS]; lock_guard<mutex> g(S.m); S.s.insert(kk); }
      int i=r-1; while(i>=0&&ix[i]==(int)M.size()-r+i)i--; if(i<0)break; ix[i]++; for(int q=i+1;q<r;q++)ix[q]=ix[q-1]+1; }
  } }
int main(int c,char**v){ int n=atoi(v[1]),E=atoi(v[2]); string md=v[3]; int p; if(md=="girth"){girth=atoi(v[4]);p=5;} else {mask=strtoul(v[4],0,0);cap7=atoi(v[5]);cap8=atoi(v[6]);p=7;}
  const char*out=nullptr; int nt=6; for(;p<c;p++){ if(!strcmp(v[p],"out"))out=v[++p]; else if(!strcmp(v[p],"thr"))nt=atoi(v[++p]); }
  vector<int>L(n+1); L[n]=E; for(int j=n;j>1;j--)L[j-1]=max(0,L[j]-2*L[j]/j);
  printf("gen n=%d E=%d %s girth=%d mask=%x caps %d %d L:",n,E,md.c_str(),girth,mask,cap7,cap8); for(int j=1;j<=n;j++)printf(" %d",L[j]); puts("");
  vector<Key> cur{Key{}};
  for(int j=1;j<n;j++){ atomic<size_t> nx{0}; vector<thread> th; for(int t=0;t<nt;t++)th.emplace_back([&]{ for(size_t i;(i=nx.fetch_add(16))<cur.size();) for(size_t q=i;q<min(i+16,cur.size());q++)extend(cur[q],j,L[j+1]); }); for(auto&t:th)t.join();
    cur.clear(); for(auto&s:sh){cur.insert(cur.end(),s.s.begin(),s.s.end()); unordered_set<Key,KH>().swap(s.s);} map<int,long>h; for(auto&k:cur){int e=0;for(u64 w:k)e+=__builtin_popcountll(w);h[e]++;}
    printf("level %d: %zu ;",j+1,cur.size()); for(auto&q:h)printf(" %d:%ld",q.first,q.second); puts(""); fflush(stdout);
    if(cur.empty()){printf("RESULT n=%d E=%d NONE (level %d empty)\n",n,E,j+1);return 0;} }
  int mx=0; for(auto&k:cur){int e=0;for(u64 w:k)e+=__builtin_popcountll(w);mx=max(mx,e);} printf("RESULT n=%d E=%d FOUND max=%d count=%zu\n",n,E,mx,cur.size());
  if(out){FILE*f=fopen(out,"w"); for(auto&k:cur){u32 a[32];dec(k,n,a);int e=0;for(int i=0;i<n;i++)e+=pc(a[i]);fprintf(f,"%d %d",n,e/2);for(int x=0;x<n;x++)for(u32 t=a[x]&((1u<<x)-1);t;t&=t-1)fprintf(f," %d-%d",x,lo(t));fputs("\n",f);}fclose(f);} }
