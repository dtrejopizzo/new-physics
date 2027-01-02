from fractions import Fraction as F
r=F(1,32)
assert 4*(2+r)*r<F(1,2)
K=16*(1+r)**2*F(65,6)
assert 32*K<6000
print('risk coefficient',32*K)
for a in (F(1),F(1,64)):
 for eta in (F(1),F(4,5)):
  for M in (1,10):
   cost=6000*M*M/(eta*a*a)
   print('a, eta, filter cap, coefficient over N',a,eta,M,cost)
