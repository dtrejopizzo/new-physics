from fractions import Fraction as F
from itertools import product
p=F(2,5);q=(1-p)/3
v=16*(1+F(16,96))
frame=1/p+3*F(5,9)/q
risk=2*v*frame*32
print('frame coefficient',frame,'risk constant',risk)
assert risk<13000
ratio=2*25*F(7,6)*32
assert ratio<1900
print('ratio variance constant',ratio,'bias constant',32*32**2)
for N in (1,2,10,100000):
 for a in (F(1,64),F(1,10),F(1)):
  h2=1/(4*max(F(1),N*a))
  assert (1-a*h2)**min(N,10)>=1-min(N,10)*a*h2
  assert 1-N*a*h2>=F(3,4)
for vs in product((F(1,64),F(1,4),F(1)),repeat=5):
 c=F(5,64)
 A=S=F(0)
 for w in vs:
  A+=w
  S+=w/max(c,A)**2
 assert S<=2/c
print('243 predictable paths, affinity floor 3/4')
