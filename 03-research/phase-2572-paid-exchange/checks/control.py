from fractions import Fraction as F
from math import factorial
T=50000
n=T//4
p,x,r,d=F(1,2),F(1,10),F(2,5),F(1,5)
assert x*x+F(45,100)**2<p*p
a=n*d*d*r*r/2
u=4*p/(n*(1-d)**2*r*r)+8/sum(a**k/factorial(k) for k in range(60))
l=1/(1+T*x*x)
assert u<F(1563,10**6) and u/l<F(784,1000)
assert F(27,100)**2/(4*p*F(3,10)**2)==F(405,1000)
print('paid upper < 0.001563, rail lower',l,'ratio < 0.784, tail exponent',a)
