import sys,io,contextlib
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q7/ep2')
import verify7b as V
V.RANKS=False; bad=[]
for m in range(39,201):
    with contextlib.redirect_stdout(io.StringIO()): left=V.run(m,m,(7,V.h7))
    if left: bad.append(m)
print('RANKS off (rank<=8 bounds only), shrink on: unresolved m in 39..200:',bad)
