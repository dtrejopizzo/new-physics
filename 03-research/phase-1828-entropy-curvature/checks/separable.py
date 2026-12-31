"""Rational certificates at the S laboratory marginals."""
from fractions import Fraction as F
from math import isqrt
a,b=F(-933,1000),F(518,1000)
p=(b-F(1,2))/(b-a)
v=-2*p*a
n=v/(2*b)+(1+v)/(-2*a)-F(1,2)
r=n/(1+n)
assert F(70,1000)<n<F(71,1000)
def root(x):
    return F(isqrt(x.numerator*10**16//x.denominator),10**8)
cross=root(v*(1+v))*(1/(2*b)-1/(2*a))
assert F(1804,1000)<2/(F(3,2)+n-2*cross)
assert 2/(F(3,2)+n-2*cross-F(4,10**8))<F(1805,1000)
assert F(3,4)*(F(571,1000)-F(250,571))<F(317,1000)**2
assert 2*n<F(377,1000)**2
for x,y,t in [(317,60,347),(F(377,2),F(377,2),381)]:
    x,y,t=[F(i,1000) for i in (x,y,t)]
    w=F(57,100)
    d=w*w-t*t
    A=1-w*x*x/d
    B=1-w*y*y/d
    C=t*(1-x*y/d)
    assert d>0 and A>0 and A*B>C*C
    assert (A+B-2*C)/(A*B-C*C)<F(1761,1000)
assert r<F(2,27)
s=lambda i:F(2,3**(i+1))
q=lambda i:F(99*(i==2),100)+s(i)/100
flag=2*((q(2)-q(1))*root(F(2))+(q(2)-q(3))*root(F(3)))**2
total=r*flag+F(4,3)*(1-r)**2
print('Gaussian separable < 1.761, S in (1.804,1.805)')
print('diagonal separable trace lower bound in millionths:',total*10**6//1)
