from fractions import Fraction as F
from itertools import product
r=F(1,32)
assert 4*r*(2+r)<F(1,2)
assert 64*16*F(65,6)<12000
for u,c in product((F(1,4),F(1,64),F(1,1000)),(F(-1),F(0),F(1))):
 t=u*u
 p=1+t+2*u*c
 m=1+t-2*u*c
 assert (p+m+2)/(2*t)==1+2/t
 for a,b,d in product((F(0),F(1,2),F(1)),repeat=3):
  assert ((a+2*u*b+t*d)+(a-2*u*b+t*d)-2*a)/(2*t)==d
assert F(8,300)<F(1,16)
print('polarization identities',3*3*27)
print('slope loss factor',4*r*(2+r),'risk coefficient',64*16*F(65,6))
for slack in (F(1,100),F(1,1000)):
 print('slack',slack,'risk floor at N=100000 eta=.8',min(1,1/(100000*F(4,5)*slack**2))/F(32))
