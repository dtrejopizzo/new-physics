from fractions import Fraction as F
from itertools import product
for n in range(1,11):
 a=list(range(1,n+1))
 for k,c in [(4,3),(8,105)]:
  assert sum(sum(x*y for x,y in zip(a,z))**k for z in product((-1,1),repeat=n))<=2**n*c*sum(x*x for x in a)**(k//2)
for i in range(1,51):
 q=F(i,50)
 for j in range(i+1):
  p=(q*q+F(j,50))/2
  assert q*q<=2*p and p<=q
for i in range(1,50):
 s=F(i,100)
 b=2*s/(3*s+F(3,2))
 assert b>2*s/(4*s+F(3,2)) and b*(3*s+F(3,2))==2*s
print('20 sign moments, 1325 replica inequalities, 49 powers')
