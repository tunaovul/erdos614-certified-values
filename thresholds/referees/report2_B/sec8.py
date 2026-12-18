# Independent re-check of REPORT2 section 8 enumeration stage.
import sys, importlib.util, collections
import os; HERE=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location("av",HERE+"/../../verify2.py")
av=importlib.util.module_from_spec(spec); spec.loader.exec_module(av)
C=av.C
# exact table cells X(u,r) used directly (my own bound source): r=3 Turan, r>=4 table
def X(u,r):
    if u<r: return C(u)
    if r==3: return u*u//4
    return av.exact[u,r]
# my own girth bound for small v (<=13): forest / rank bounds / Turan-type, independent re-implementation
def mygir(v,g):
    if g<=3: return C(v)
    if v<g: return max(v-1,0)
    A2=-(-3*g//2)-1; A3=2*g-2; A4=-(-9*g//4)-3
    if v<A2: return v
    if v<A3: return v+1
    if v<A4: return v+2
    # known ex(v; girth>=5) for v<=13: 0,1,2,3,5,6,8,10,12,15,16,18,21 ; girth>=4: floor(v^2/4)
    cap=v*v//4
    if g>=5: cap=min(cap,[0,0,1,2,3,5,6,8,10,12,15,16,18,21][v])
    return cap
def myimpossible(v,e,forb):
    a=3
    for g in range(3,v+2):
        if g in forb: continue
        if a<g and (a==3 or 2*(a-1)<g):
            if e>mygir(v,g)+(C(a-2) if a>=4 else 0): return True
        a=g+1
    return False
sigs=collections.defaultdict(dict)
for line in open(sys.argv[1]):
    t,s,I,f6,f7,cnt=map(int,line.split())
    sigs[t,s][I,f6,f7]=cnt
def survivors(t,s,I,f6,f7,useown):
    u=20-t; out=[]
    orders=[i for i in range(3,t+1) if I>>i&1]
    for l in range(u+1):
        b=44-s-l
        if b<0 or b>C(u): continue
        if useown:
            if any(b>X(u,9-i) for i in orders if 9-i>=3): continue
            if myimpossible(u,b,{9-i for i in orders}|{9}): continue
        else:
            if any(b>av.P(u,9-i,3) for i in orders if 9-i>=3): continue
            if av.impossible(u,b,{9-i for i in orders}|{9}): continue
        if 2*l>u and f6: continue
        if (b<2*l or b>C(u)-C(l)) and f7: continue
        out.append((l,b))
    return out
for (t,s),d in sorted(sigs.items()):
    for (I,f6,f7),cnt in sorted(d.items()):
        for own in (0,1):
            sv=survivors(t,s,I,f6,f7,own)
            orders=[i for i in range(3,t+1) if I>>i&1]
            if sv:
                print("survivor t=%d s=%d orders=%s full6=%d full7=%d own=%d (l,b)=%s n=%d"%(t,s,orders,f6,f7,own,sv,cnt))
                assert t==8 and s==9 and all(b>=29 for l,b in sv)
print("my enumeration: all survivors have t=8,s=9,b>=29")
# compare with the verifier's own generator + profiles
for (t,s),d in sorted(sigs.items()):
    mine=set(d)
    theirs=set(); n=0
    for adj in av.graphs(t,s):
        n+=1
        I,marks=av.profiles(adj)
        mask=sum(1<<i for i in I)
        theirs.add((mask,int(len(marks[6])==C(t+1)),int(len(marks[7])==C(t+1))))
    print(t,s,"verifier leaves",n,"signatures mine/theirs",len(mine),len(theirs),"equal" if mine==theirs else "DIFFER %s %s"%(mine-theirs,theirs-mine))
