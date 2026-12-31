from fractions import Fraction as F
from math import prod
from itertools import combinations_with_replacement
r=[F(i*i,16) for i in range(4)]
bounds=[prod((4+x)/abs(x-y) for y in r if x!=y) for x in r]
C=4*sum(x*x for x in bounds)
def coeff(z):
 return [prod(x-y for y in z)/prod(x-y for y in r if x!=y) for x in r]
for roots in combinations_with_replacement([F(1),F(2),F(3),F(4)],3):
 a=coeff(roots)
 assert sum(a)==1 and all(abs(x)<=b for x,b in zip(a,bounds))
 for y in roots:
  assert sum(c/(1-x/y) for c,x in zip(a,r))==0
# Check weighted isometry identity for a two-level tangent and pinching
for q in [F(1,100000),F(1,4),F(1,2)]:
 for i in range(4):
  t=F(4-i,8)
  u=t*q+(1-t)*(1-q)
  v=1-u
  assert (1/u+1/v)/2==2/(1-r[i]*(2*q-1)**2)
  assert u*(1/u)**2+v*(1/v)**2==1/u+1/v
print('Coefficient bounds',*[str(x) for x in bounds])
print('C',C,'per pair multiplier',1/(2304*C))
