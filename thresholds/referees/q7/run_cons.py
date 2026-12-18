import sys,time
from cons import *
# 1) cross-validate the structured counter against literal brute force
k=9; mode,e,x=lengths(9)
for where in (0,5,12,20):
    G,N=whole(9,x,mode,e,where); assert N==H7(9)
    t=time.time(); cc=core_counts(G,9,12); t=time.time()-t
    line=[]
    for m in (3,5,9,10,11,12):
        b,_=brute(G,m,"x"); line.append((m,cc[m],b)); assert b==cc[m],(m,cc[m],b)
    print(f"k=9 bridge at {where}: N={N}, n={len(G)}; (order, structured count, brute count): {line}  [{t:.1f}s]",flush=True)
# a bad graph on purpose: k=9 lengths attached to K_8 (k=7), K_9 (k=8): cores of order k+2 exist
for kk in (7,8):
    G,N=whole(kk,x,"bridge",None,0); cc=core_counts(G,kk,kk+3)
    for m in (kk+1,kk+2,kk+3):
        b,_=brute(G,m,"x"); assert b==cc[m]
    print(f"control: k=9 subdivision on K_{kk+1}: cores of order {kk+2}: structured {cc[kk+2]} brute {brute(G,kk+2,'x')[0]}")
# ident control: residue-4 row at k=16 is big; use ident with k=10 lengths? build a small ident control from row 4 shrunk
x4=[max(1,v-2) for v in lengths(16)[2]]
for kk in (6,7):
    G,N=whole(kk,x4,"ident",0,1); cc=core_counts(G,kk,kk+3)
    for m in (kk+1,kk+2,kk+3):
        b,_=brute(G,m,"x"); assert b==cc[m],(m,b,cc[m])
    print(f"control ident: n={len(G)} k={kk}: cores of order {kk+2}: {cc[kk+2]} (brute agrees)")
