from fractions import Fraction as F
x=F(2,3)
a=4*sum(x**(2*j+1)/(2*j+1) for j in range(40))
b=a+4*x**81/(81*(1-x*x))
def atan(k):
    return sum(F((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(20))
p=16*atan(5)-4*atan(239)
e=F(20,5**41)
from math import isqrt
for name,l,u in [('B',12*a,12*b),('H',9*a*a+144*(p-e)**2,9*b*b+144*(p+e)**2)]:
    i=isqrt(l.numerator*10**12//l.denominator)
    assert F(i,10**6)**2<l<u<F(i+1,10**6)**2
    print(name,'in',i,i+1,'units of 1e-6')
