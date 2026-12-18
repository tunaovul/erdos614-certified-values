"""Referee spot checks of q4.py rules against independent data. Read-only import of q4."""
import sys, json, itertools
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q4')
import q4
from q4 import gir, cap, P, nopath, C, M, H4
import numpy as np

bad=0
# (a) gir vs F(g,beta) from kernels.py
try:
    F=json.load(open(HERE+'/F.json'))
    n=0
    for g_,row in F.items():
        g=int(g_); row={int(b):v for b,v in row.items()}
        bm=max(row)
        for v in range(1,row[bm]+40):
            beta=max(b for b in row if row[b]<=v)
            lower=v-1+beta if beta>0 else v-1
            n+=1
            if gir(v,g)<lower:
                print('GIR VIOLATION g=%d v=%d gir=%d true>=%d'%(g,v,gir(v,g),lower)); bad+=1
            # tightness report where exact (beta<bm means exact value)
    print('(a) gir vs kernel table: %d cells checked'%n)
    # tightness: where is gir exact?
    for g in (5,6,7,8,10,12):
        row={int(b):v for b,v in F[str(g)].items()}; bm=max(row)
        ex=[(v,v-1+max(b for b in row if row[b]<=v),gir(v,g)) for v in range(g,row[bm])]
        print('   g=%d (v, exact ex, gir):'%g,[x for x in ex if x[1]!=x[2]][:12],'<- cells where gir is not tight')
except FileNotFoundError:
    print('no F.json')

# (b) known extremal data (literature values recalled by the referee; lower bounds suffice for soundness)
cages={(10,5):15,(14,6):21,(24,7):36,(30,8):45,(58,9):87,(70,10):105,(112,11):168,(126,12):189}
for (v,g),e in cages.items():
    if gir(v,g)<e: print('CAGE VIOLATION',v,g,gir(v,g),e); bad+=1
ex5=[0,0,1,2,3,5,6,8,10,12,15,16,18,21,23,26,28,31,34,38,41,44,47,50,54,57,61,65,68,72,76,80,85]  # ex(n;{C3,C4}) n=0..32
for v in range(1,33):
    if gir(v,5)<ex5[v]: print('EX5 VIOLATION',v,gir(v,5),ex5[v]); bad+=1
print('(b) gir(v,5) minus ex(v;C3,C4), v=5..32:',[gir(v,5)-ex5[v] for v in range(5,33)])
# Moore-type lower bounds: (3,g)-cage orders give cubic graphs: gir(v,g)>=3v/2 at v=cage order
print('(b) cages ok' if not bad else '(b) FAIL')

# (c) brute force all graphs on v<=7 vertices: X(v,r), and max edges avoiding any set of core orders
def brute(v):
    pairs=list(itertools.combinations(range(v),2)); ne=len(pairs)
    G=np.arange(1<<ne,dtype=np.uint32)
    rows=[np.zeros(1<<ne,dtype=np.uint8) for _ in range(v)]
    for idx,(a,b) in enumerate(pairs):
        bit=((G>>idx)&1).astype(np.uint8)
        rows[a]|=bit<<b; rows[b]|=bit<<a
    pop=np.array([bin(x).count('1') for x in range(256)],dtype=np.uint8)
    ecount=sum(pop[((G>>(8*i))&255)] for i in range(4)).astype(np.int32)
    orders=np.zeros(1<<ne,dtype=np.uint16)
    for S in range(1,1<<v):
        k=bin(S).count('1')
        if k<3: continue
        ok=np.ones(1<<ne,dtype=bool)
        for i in range(v):
            if S>>i&1: ok&=pop[rows[i]&S]>=2
        orders[ok]|=1<<k
    return ecount,orders
for v in range(3,8):
    ec,od=brute(v)
    cnt=0
    for Fm in range(1<<(v-2)):
        Fset={r for r in range(3,v+1) if Fm>>(r-3)&1}
        mask=sum(1<<r for r in Fset)
        true=int(ec[(od&mask)==0].max())
        c=cap(v,Fset)
        for r in Fset: c=min(c,P(v,r))
        cnt+=1
        if c<true: print('CAP VIOLATION v=%d F=%s cap=%d true=%d'%(v,sorted(Fset),c,true)); bad+=1
        if cap(v,Fset)<true: print('cap alone VIOLATION',v,sorted(Fset)); bad+=1
    for r in range(3,v+1):
        true=int(ec[(od>>r&1)==0].max())
        if P(v,r)<true: print('P VIOLATION',v,r,P(v,r),true); bad+=1
        if (v,r) in q4.exact and q4.exact[v,r]!=true: print('TABLE MISMATCH',v,r,q4.exact[v,r],true); bad+=1
    # girth
    for g in range(3,v+2):
        mask=sum(1<<r for r in range(3,g))
        true=int(ec[(od&mask)==0].max())
        if gir(v,g)<true: print('GIR brute VIOLATION',v,g,gir(v,g),true); bad+=1
    print('(c) v=%d: %d forbidden sets, P, gir checked against brute force'%(v,cnt))

# (d) Lemma DL / nopath brute force for t<=8
def dl_check(t,pcap=None):
    global bad
    pairs=list(itertools.combinations(range(t),2))
    tested=0; applicable=0
    for q in (1,2):
        ps=[p for p in range(0,C(t)-t+1) if nopath(t,p,q)]
        # nopath must be monotone in p (it is used with pmax)
        if ps: assert ps==list(range(0,max(ps)+1)),(t,q,ps)
        if not ps: continue
        pm=max(ps) if pcap is None else min(max(ps),pcap)
        for p in range(0,pm+1):
            for miss in itertools.combinations(range(len(pairs)),p):
                adj=[(1<<t)-1-(1<<i) for i in range(t)]
                for idx in miss:
                    a,b=pairs[idx]; adj[a]&=~(1<<b); adj[b]&=~(1<<a)
                if min(bin(x).count('1') for x in adj)<2: continue
                applicable+=1
                # which q-sets are deletable (leave min degree>=2)?
                good=[]
                for D in itertools.combinations(range(t),q):
                    dm=sum(1<<i for i in D); keep=((1<<t)-1)^dm
                    if all(bin(adj[i]&keep).count('1')>=2 for i in range(t) if not dm>>i&1): good.append(dm)
                for a in range(t):
                    for b in range(a,t):
                        tested+=1
                        mk=(1<<a)|(1<<b)
                        if not any(dm&mk==0 for dm in good):
                            print('DL VIOLATION t=%d q=%d p=%d miss=%s marks=%d,%d'%(t,q,p,[pairs[i] for i in miss],a,b)); bad+=1
        print('(d) DL t=%d q=%d: nopath true for p<=%d (tested p<=%d), cores %d, mark pairs %d'%(t,q,max(ps),pm,applicable,tested),flush=True)
for t in range(4,9): dl_check(t)
dl_check(9,5)
dl_check(10,4)
print('TOTAL VIOLATIONS',bad)
