import sys, q4t
from collections import Counter
from q4t import *
mlo,mhi=int(sys.argv[1]),int(sys.argv[2]); detail=len(sys.argv)>3
tot=Counter()
import io,contextlib
for m in range(mlo,mhi):
    q4t.TR.clear()
    with contextlib.redirect_stdout(io.StringIO()) as f: q4t.run(m,m+1,6,True)
    out=f.getvalue().splitlines()[0]
    c=Counter((x[4],x[3]) for x in q4t.TR)
    tot.update(c)
    if detail:
        print(out[:200])
        for x in q4t.TR: print('   ',x if len(str(x))<230 else str(x)[:230])
print(dict(tot))
