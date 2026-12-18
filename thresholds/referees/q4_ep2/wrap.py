# referee wrapper: direct recursion with restricted certificates
import sys
import os; HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE+'/../../q4/ep2')
import excl as X, chain2, q4
from q4 import C,H4
def direct(m,cert,lamoff=0,dmax=9,use_allowed=True,top=None):
    q4.ok4m.clear(); q4.ok4m.update(x for x in cert if x<m)
    q4.P.cache_clear(); q4._ref=None
    X.MEMO.clear(); X.ALLOWED.clear(); X.LOG.clear(); X.TRACE.clear(); X.STAT.clear()
    X.gir.cache_clear(); X._gir0.cache_clear(); X.packmax.cache_clear()
    X.ALL=True
    kn=chain2.knowledge(m,lamoff,0,dmax)
    if use_allowed: X.ALLOWED.update(kn)
    N=H4(m-2)-1; E=C(m-1)+N+4+lamoff
    return X.excl(m-1+N,E,m,frozenset([m]),top=(lamoff==0) if top is None else top)
if __name__=='__main__':
    for m in [11,13,15,16,17,19,21,23]:
        print(m,'cert10only',direct(m,[10]),'nocert',direct(m,[]),'noALLOWED',direct(m,[10,12,14,18,20,22],use_allowed=False),'top=False',direct(m,[10,12,14,18,20,22],top=False))
    for m in [12,14,18,20,22,24,25]:
        print(m,'full cert',direct(m,[10,12,14,18,20,22]))
