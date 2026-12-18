from math import comb,isqrt
from pathlib import Path
import re
def c(n):return n*(n-1)//2
def j(m):return (3*m-7)//2
def v(m):return j(m)+m-1
def E(m,N):return c(m-1)+N+2+(N>=j(m))
def exact():
 p=(Path(__file__).resolve().parent/'materials'/'exact_1.md').read_text()
 for k,start,end,vals in re.findall(r'^\| (\d+) \| (\d+)\.\.(\d+) \| ([\d *]+)',p,re.M):
  k=int(k)
  for n,f in enumerate(map(int,vals.replace('*','').split()),int(start)):
   yield (n,k+2),c(n)-f
ex=dict(exact())
from functools import lru_cache
@lru_cache(None)
def ub(n,r):
 if (n,r) in ex:return ex[n,r]
 if n<r:return c(n)
 if r==3:return n*n//4
 if r==4:return (n+isqrt(n*n*(4*n-3)))//4
 if r>=6 and n<=v(r):return c(r-1)+n-r+1+(n>=2*r-3)+(n>=v(r))
 return (ub(n-1,r)*n)//(n-2)
def survive(m,t,N,esmax=None):
 u=N+m-1-t
 B=E(m,N)-u
 if esmax is None:esmax=t*t//4
 return [(s,B-s) for s in range(t,esmax+1) if B-s<=ub(u,t+1) and all(s<=ub(t,r) or B-s<=ub(u,m-r) for r in range(3,m-2))]
if __name__=='__main__':
 for m in range(10,50):
  N=j(m)
  t=m-1
  p=survive(m,t,N)
  if not p: print(m,'none');continue
  s,b=p[-1]
  req=[i for i in range(3,m) if b>ub(N,i)]
  print(m,N,s,b, req[0:1],req[-1:], 'S allowed',[i for i in range(3,m) if m-i not in req])
