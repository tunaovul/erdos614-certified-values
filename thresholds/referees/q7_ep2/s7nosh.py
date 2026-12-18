import sys
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q7/ep2')
import s7
from s7 import S, H7, setup
s7.USE_SHRINK[0]=False
for k in (40,48):
    m=k+2; setup(m,[],[]); print('no shrink k',k,'pre-jump',S.decide(m,H7(k)-1,7),flush=True)
