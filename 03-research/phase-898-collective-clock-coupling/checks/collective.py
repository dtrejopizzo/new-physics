from fractions import Fraction as F
from math import factorial
n=1800
r=F(66,100)
assert (3-r*r+F(1,n))/(2*r)<2
assert 3000*F(4,5)*F(899,1000)-n>350
for x,lim in [(F(2*350**2,3000),1000),(n*F(11,100)**2/2,50000),(F(2*2197**2,9*97000),2000)]:
    assert sum(x**k/factorial(k) for k in range(25))>lim
assert F(3*n*n,4096)<(8-F(3,4))**4
L=F(97,100)*F(999,1000)**2*(1-16*(F(2,990)+F(2,100000)))*F(4,5)*F(899,1000)*F(3,4)
score=L-(4802*256+F(17*97001,2))/10**8
assert score>F(48,100)
print('mean lower',score,'triangle dimension',1801*1802//2)
