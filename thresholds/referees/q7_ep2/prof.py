import sys,io,contextlib,time
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q7/ep2')
import verify7b as V
V.SHRINK=False
for m in (150,300,420):
    t0=time.time()
    with contextlib.redirect_stdout(io.StringIO()): left=V.run(m,m,(7,V.h7))
    print(m,len(left),round(time.time()-t0,1),flush=True)
