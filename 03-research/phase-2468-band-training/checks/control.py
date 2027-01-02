from fractions import Fraction as F
from itertools import product
for count in range(1,101):
 assert F(1,5)+sum(F(1,8*2**j+1) for j in range(count))<=F(7,10)
for labels in product(range(3),repeat=5):
 for i in range(3):
  f=sum(min(labels[j],labels[k])==i for j in range(5) for k in range(j))
  t=sum(labels[j]==i and labels[k]>=i for j in range(5) for k in range(5) if j!=k)
  assert f<=t<=2*f
for i in range(1,50):
 s=F(i,100)
 p=max(4*s+F(3,2),2*s+2)
 assert F(3,2)-p<=-4*s and 2-p<=-2*s
for a,b,e in product(range(12),repeat=3):
 chosen=a if a+e>=b-e else b
 assert chosen>=max(a,b)-2*e
print('100 budgets, 729 endpoint counts, 49 powers, 1728 selections')
