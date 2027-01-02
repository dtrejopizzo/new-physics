from fractions import Fraction as F
from itertools import product
for a,eta,h in product((F(1),F(1,10),F(1,64),F(1,640)),(F(1),F(4,5),F(1,20)),(F(0),F(1,2))):
 l=1-eta
 w=a+(1-a)*l
 assert (a+l)/2<=w<=a+l
 # Success records on A before and after thinning, summing B.
 failed=(1-a)/2
 empty=a*l+(1-a)*l*l/2
 two=(1-a)*eta**2/2
 one=[a*eta*(1+s*h)/2+(1-a)*eta*l/2 for s in (-1,1)]
 assert sum(one)+two+empty+failed==1 and sum(one)==eta*w
 pair=[eta**2*(w+s*a*h)/4 for s in (-1,0,0,1)]
 assert sum(pair)==eta**2*w and min(pair)>=0
 for k in (1,2):
  J=eta**k*a*a/(a+l)
  for N in (1,100000):
   h2=1/(8*max(1,N*J))
   assert N*eta**k*a*a*h2/w<=F(1,4)
print('24 parameter triples and both testing powers checked')
K=64*F(65,6)
assert 64*K<45000
print('upper coefficient',64*K)
for k in (1,2):
 for a in (F(1,64),F(1,640)):
  eta=F(4,5)
  print('power',k,'vacancy',a,'risk scale at 100000 attempts',(a+1-eta)/(100000*eta**k*a*a))
