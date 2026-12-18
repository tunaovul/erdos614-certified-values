// Referee's independent generator for the class F (no 9-core; 7-cores <= CAP7 edges; 8-cores <= CAP8 edges).
// usage: indep n E [cap7 cap8 [forbid9]]
// Decides whether a class graph on n vertices with >= E edges exists.  Written from the definitions, sharing no
// code with exact.c/class.c.  Pruning: only the elementary lower threshold
//   L_n = E,  L_{j-1} = L_j - floor(2 L_j / j)   (delete a minimum-degree vertex),
// no upper cutoff table.  Isomorph rejection: own canonical form (colour refinement + individualisation).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <array>
#include <algorithm>
#include <unordered_set>
#include <map>
using namespace std;
typedef array<uint64_t,4> Code;
struct H { size_t operator()(const Code&c) const { uint64_t h=0; for(int i=0;i<4;i++){ h^=c[i]+0x9E3779B97F4A7C15ULL+(h<<6)+(h>>2); h*=0xC2B2AE3D27D4EB4FULL; h^=h>>31; } return h; } };
static int CAP7=9, CAP8=11, FORB=9;
static int n; static uint32_t adj[24];
static inline int pc(uint32_t x){ return __builtin_popcount(x); }

// ---- canonical form ----
static void refine(vector<int>&col){
    for(;;){
        vector<pair<vector<int>,int>> sig(n);
        for(int v=0;v<n;v++){ vector<int> s; s.push_back(col[v]); vector<int> nb;
            for(int u=0;u<n;u++) if(adj[v]>>u&1) nb.push_back(col[u]);
            sort(nb.begin(),nb.end()); s.insert(s.end(),nb.begin(),nb.end()); sig[v]={s,v}; }
        vector<vector<int>> keys; for(auto&p:sig) keys.push_back(p.first);
        sort(keys.begin(),keys.end()); keys.erase(unique(keys.begin(),keys.end()),keys.end());
        vector<int> nc(n); int distinct_old=0;
        { vector<int> t=col; sort(t.begin(),t.end()); distinct_old=unique(t.begin(),t.end())-t.begin(); }
        for(int v=0;v<n;v++) nc[v]=lower_bound(keys.begin(),keys.end(),sig[v].first)-keys.begin();
        col=nc;
        if((int)keys.size()==distinct_old) return;
    }
}
static Code best; static bool have;
static void leafcode(const vector<int>&col){
    int pos[24]; for(int v=0;v<n;v++) pos[v]=col[v];      // colours are 0..n-1 distinct
    Code c={0,0,0,0};
    for(int v=0;v<n;v++) for(int u=0;u<v;u++) if(adj[v]>>u&1){
        int a=pos[u],b=pos[v]; if(a>b) swap(a,b); int bit=b*(b-1)/2+a; c[bit>>6]|=1ULL<<(bit&63); }
    if(!have || c<best){ best=c; have=true; }
}
static void search(vector<int> col){
    refine(col);
    // find the non-singleton class with smallest colour
    int cnt[24]={0}; for(int v=0;v<n;v++) cnt[col[v]]++;
    int target=-1; for(int c=0;c<n;c++) if(cnt[c]>1){ target=c; break; }
    if(target<0){ leafcode(col); return; }
    vector<int> tried;
    for(int v=0;v<n;v++) if(col[v]==target){
        bool twin=false;
        for(int u:tried) if((adj[u]&~(1u<<v))==(adj[v]&~(1u<<u))){ twin=true; break; }
        if(twin) continue;
        tried.push_back(v);
        vector<int> c2(n); for(int u=0;u<n;u++) c2[u]=2*col[u]+1; c2[v]=2*col[v];   // v first in its class
        // renumber to 0..k-1 preserving order
        vector<int> t=c2; sort(t.begin(),t.end()); t.erase(unique(t.begin(),t.end()),t.end());
        for(int u=0;u<n;u++) c2[u]=lower_bound(t.begin(),t.end(),c2[u])-t.begin();
        search(c2);
    }
}
static Code canon(){ vector<int> col(n); for(int v=0;v<n;v++) col[v]=pc(adj[v]);
    vector<int> t=col; sort(t.begin(),t.end()); t.erase(unique(t.begin(),t.end()),t.end());
    for(int v=0;v<n;v++) col[v]=lower_bound(t.begin(),t.end(),col[v])-t.begin();
    have=false; search(col); return best; }
static void decode(const Code&c,int j){ for(int v=0;v<j;v++) adj[v]=0;
    for(int b=1;b<j;b++) for(int a=0;a<b;a++){ int bit=b*(b-1)/2+a; if(c[bit>>6]>>(bit&63)&1){ adj[a]|=1u<<b; adj[b]|=1u<<a; } } }

int main(int argc,char**argv){
    int nt=atoi(argv[1]), E=atoi(argv[2]);
    if(argc>4){ CAP7=atoi(argv[3]); CAP8=atoi(argv[4]); } if(argc>5) FORB=atoi(argv[5]);
    if(nt>22) return 1;
    vector<int> L(nt+1); L[nt]=E; for(int j=nt;j>=2;j--) L[j-1]=max(0,L[j]-(2*L[j])/j);
    printf("# indep n=%d E>=%d caps %d %d forbid %d ; lower thresholds L_1..L_n:",nt,E,CAP7,CAP8,FORB); for(int j=1;j<=nt;j++) printf(" %d",L[j]); printf("\n");
    vector<Code> cur; cur.push_back(Code{0,0,0,0});
    for(int j=1;j<nt;j++){                      // parents on j vertices, children on j+1
        unordered_set<Code,H> seen; vector<Code> nxt; map<int,long> hist;
        struct Bad{ uint32_t T, D; int e, sz; };
        for(const Code&pc_:cur){
            decode(pc_,j); int deg[24], e=0; for(int v=0;v<j;v++){ deg[v]=pc(adj[v]); e+=deg[v]; } e/=2;
            // subsets T of the parent that could form a violating set with the new vertex
            vector<Bad> bads;
            for(int sz=7;sz<=FORB;sz++){ if(sz!=7&&sz!=8&&sz!=FORB) continue; if(j<sz-1) continue;
                uint32_t full=(1u<<j)-1;
                for(uint32_t T=(1u<<(sz-1))-1; T<=full; ){
                    uint32_t D=0; int eT=0; bool ok=true;
                    for(uint32_t t=T;t;t&=t-1){ int v=__builtin_ctz(t); int c=pc(adj[v]&T); if(c==0){ok=false;break;} if(c==1) D|=1u<<v; eT+=c; }
                    if(ok) bads.push_back({T,D,eT/2,sz});
                    uint32_t c=T&-T, r=T+c; T=(((r^T)>>2)/c)|r;
                }
            }
            for(uint32_t Nb=0; Nb<(1u<<j); Nb++){
                int d=pc(Nb); int ec=e+d;
                if(ec<L[j+1]) continue;
                bool mind=true; for(int v=0;v<j;v++) if(deg[v]+(int)(Nb>>v&1)<d){ mind=false; break; }
                if(!mind) continue;                 // new vertex must be a minimum-degree vertex of the child
                bool viol=false;
                for(const Bad&b:bads){ if((b.D&~Nb)) continue; int x=pc(Nb&b.T); if(x<2) continue;
                    int es=b.e+x;
                    if(b.sz==FORB || (b.sz==7&&es>CAP7) || (b.sz==8&&es>CAP8)){ viol=true; break; } }
                if(viol) continue;
                n=j+1; adj[j]=Nb; for(int v=0;v<j;v++) if(Nb>>v&1) adj[v]|=1u<<j;
                Code c=canon();
                for(int v=0;v<j;v++) adj[v]&=~(1u<<j); adj[j]=0;
                if(seen.insert(c).second){ nxt.push_back(c); hist[ec]++; }
            }
        }
        printf("level %d : %zu graphs ; by edges:",j+1,nxt.size()); for(auto&p:hist) printf(" %d:%ld",p.first,p.second); printf("\n"); fflush(stdout);
        cur.swap(nxt); if(cur.empty()){ printf("RESULT n=%d E=%d : NONE (level %d empty)\n",nt,E,j+1); return 0; }
    }
    int mx=-1; for(const Code&c:cur){ int e=0; for(int i=0;i<4;i++) e+=__builtin_popcountll(c[i]); mx=max(mx,e); }
    if(mx<0) printf("RESULT n=%d E=%d : NONE\n",nt,E); else printf("RESULT n=%d E=%d : FOUND max=%d\n",nt,E,mx);
}
