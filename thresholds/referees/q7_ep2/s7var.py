import sys
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q7/ep2')
import s7
from s7 import S, H7, setup
import shrink
dl=int(sys.argv[3]); norec=int(sys.argv[4])
s7.shrink_girth=lambda m,t,p: m-min(t,shrink.r0(t,p)+dl)+1
if norec:  # no rank recursion beyond rank 8
    s7.ord_rank=lambda r,g: shrink.wr(min(r,8),g)-min(r,8)+1
cm=[];cp=[]
for k in range(int(sys.argv[1]),int(sys.argv[2])+1):
    m=k+2; setup(m,cm,cp); a=S.decide(m,H7(k)-1,7)
    if a: cm.append(m)
    setup(m,cm,cp); b=a and S.decide(m,H7(k),8)
    if b: cp.append(m)
    print('variant r0+%d norec=%d k=%d pre-jump %s jump %s'%(dl,norec,k,a,b),flush=True)
