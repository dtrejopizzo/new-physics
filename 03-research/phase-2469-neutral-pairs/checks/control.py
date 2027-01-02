from itertools import product
from fractions import Fraction as F
pairs=list(product(range(2),repeat=2))
hits=[(i,j) for i in pairs for j in pairs if all((b-a-1)%3==0 for a,b in zip(i,j))]
assert hits==[((0,0),(1,1))]
for m in range(4,104):
 assert F(1,m*m)<=F(1,8)
 for i in range(1,31):
  e=F(1,i)
  d=max(e,F(1,m))
  k=d/e
  assert min(e,m*e*e)==e/k
  assert d*d/(k*k*e)==e
print('16 character pairs, 100 minors, 3000 balance checks')
