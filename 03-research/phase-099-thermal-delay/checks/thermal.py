"""Sufficient dimensionless thermal region with rational inequalities."""
from fractions import Fraction as F
a,g,k,eta=F(3,4),3,64,F(49,50)
assert 10*sum(j*j for j in range(1,k+1))<946**2
r=8*a/(9*k*(1-(a/(k+1))**2)**2)
s=1-g*g*a*r-(1-eta)*g*a
assert s>F(88,100)
b=a*(1-10*a*a/36)
K=(2*a+F(11,7)*a*a)/(6*b)
x=g*b/2
L=x-x**3/6+x**5/120-x**7/5040-4*K*K/8*g*(a-b)/2
assert L>0
D2=1-L*L
lower=4/(100000*D2/(1-D2/72)+288*10)
print("gain lower",s,"leakage amplitude lower",L,"discard risk lower",lower)
assert lower>F(94,10**6)
