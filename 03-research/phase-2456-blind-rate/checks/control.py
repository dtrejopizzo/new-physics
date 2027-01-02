from fractions import Fraction as F
from math import isqrt
for L in range(1,10001):
 m=(1+isqrt(1+8*L))//2
 if m*(m-1)//2<L: m+=1
 assert m*m<=16*L and L<=m*(m-1)//2<=3*L
for j in range(1,61):
 N=2**j
 assert 2*87*sum(N//(400*(k+1)**2) for k in range(j+1))<=N
for j in range(1,50):
 s=F(j,100)
 a=2*s/(4*s+F(3,2))
 assert a>s/(1+2*s) and a*(4*s+F(3,2))==2*s
for S in range(6,100):
 for h in range(6,S+1):
  assert 2*S+6<=3*S and S*h>=6*S
print('10000 edge scales, 60 budgets, 49 powers and selection controls')
