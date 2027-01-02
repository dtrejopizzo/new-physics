from fractions import Fraction as F
from math import comb
for inv in (1,64,640,6400):
 m=(384*inv-1).bit_length()
 assert 2**(m-1)<384*inv<=2**m
 C2=F(4**m,comb(2*m,m))
 upper=next(j for j in range(1,1000) if j*j>=10000*C2)
 # T-scaled derivative divided by 2pi, largest carrier plus envelope
 print('1/a',inv,'m',m,'BT',8*(m+1),'C ceiling in hundredths',upper,'slew multiplier',7*(m+1)+F(m,2))
assert 2*F(22,7)*3/64<F(1,3)
for a in (F(1),F(1,64),F(1,640)):
 eta=F(4,5)
 w=a+(1-a)*(1-eta)
 for k in (1,2):
  b=eta**k*w/(2**k)
  slope=eta**k*a/(2**k)
  assert 2*slope**2/b==eta**k*a*a/(2**(k-1)*w)
print('two informative eigenvalues checked')
