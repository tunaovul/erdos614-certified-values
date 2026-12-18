import sys,os,io,contextlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.argv=[sys.argv[0]]+sys.argv[1:]
import verify7b as V
for m in map(int,sys.argv[1:]):
    with contextlib.redirect_stdout(io.StringIO()): left=V.run(m,m,(7,V.h7))
    k=m-2; print("m",m,"k",k,"H6",V.h6(k),"H7",V.h7(k))
    rng={}
    for (mm,N,t,s),info in sorted(left.items()):
        key=(N-V.h7(k),m-t); p=V.C(t)-s
        rng.setdefault(key,[]).append(p)
    for key,ps in sorted(rng.items()):
        t=m-key[1]
        print("  N-H7,d",key,"t",t,"2t-6=",2*t-6,"p values",min(ps),"..",max(ps),"count",len(ps),"contiguous",len(ps)==max(ps)-min(ps)+1)
    # one sample
    key=sorted(left)[0]; print("  sample",key,left[key])
