from itertools import combinations
from math import comb
from fractions import Fraction as F
for k in range(2,10):
 full=(1<<(2*k))-1
 x=sum(1<<(2*i) for i in range(k))
 def parity(y):
  out=1
  for i in range(k):
   out*=((y>>(2*i))&1)-((y>>(2*i+1))&1)
  return out
 count=[0]*(k+1)
 signed=count.copy()
 kept=count.copy()
 for bits in combinations(range(2*k),k):
  y=sum(1<<i for i in bits)
  j=k-bin(x&y).count("1")
  count[j]+=1
  signed[j]+=parity(y)
  kept[j]+=abs(parity(y))
  assert parity(y^full)==(-1)**k*parity(y)
 for j in range(k+1):
  assert count[j]==comb(k,j)**2
  assert kept[j]==comb(k,j)
  assert F(signed[j],count[j])==F((-1)**j,comb(k,j))
 print(k,sum(count),sum(kept),signed[1])
p=F(2,6)
assert p-(1-p)/2==0 and p+(1-p)/2==F(2,3)
