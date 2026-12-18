from common import *
R=load(12); print("rank-7 cubic multigraphs:",len(R))
data=[]
for E in R:
    cyc=cycles(12,E); A=cmat(cyc,18)
    rat=solve(A,np.ones(len(cyc)),18,integer=False)
    data.append((rat,E,cyc))
data.sort(key=lambda t:t[0])
pickle.dump(data,open(os.path.join(HERE,"rank7data.pkl"),"wb"))
from collections import Counter
print(sorted(Counter(round(d[0],4) for d in data).items())[:8])
for rat,E,cyc in data[:3]:
    print(rat,E,len(cyc))
