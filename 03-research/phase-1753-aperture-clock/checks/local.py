from fractions import Fraction as F
n=64
p=F(99999,100000)
c=F(63,64)
v=F(99,100)
lower=p**(n+2)*(c+v*v*c**63)
assert lower>F(134,100)>F(4,3)
print('trace per incident >',lower*10000//1,'/10000')
print('shots',1562*n)
