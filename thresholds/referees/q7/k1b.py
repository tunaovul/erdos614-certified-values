import pickle, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from k0 import solve_int
E,cyc,y,load,cap=pickle.load(open("k1_q1.pkl","rb"))
assert cap==8 and all(l==8 for l in load) and sum(y)==27
supp=[j for j in range(len(cyc)) if y[j]>0]; ys=[y[j] for j in supp]
Ms=[[1 if e in cyc[j] else 0 for e in range(18)] for j in supp]
def T(g): return (10*g+2)//3+(g%2)
def vecs(B):
    out=[]
    def rec(i,left,cur):
        if i==len(ys):
            if left==0: out.append(cur[:])
            return
        for v in range(left//ys[i]+1):
            cur.append(v); rec(i+1,left-v*ys[i],cur); cur.pop()
    rec(0,B,[]); return out
for g in range(7,41):
    W=T(g)-1; B=8*W-27*g
    if B<0: continue
    sv=vecs(B); res,rank=solve_int(Ms,[[g+s for s in v] for v in sv])
    print(f"g={g}: W=T-1={W}: 8W-27g={B}; slack vectors {len(sv)}; integer solutions: {sum(res)} (rank {rank})")
