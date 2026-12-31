from fractions import Fraction as F
from math import isqrt
b,k=16,2335
z=F(253,250)
q=F(199,200)**8
p=q/4
def mgf(x):
    assert (1-x)*z<1
    return x*z/(1-(1-x)*z)
assert mgf(p)**(k+1)*mgf(q)**(b*k)/z**50000<F(1,10**6)
for j,c in [(0,980),(10,990),(20,995),(20,999)]:
    d=F(c,1000)
    r=F(j,k)
    v=(1-d*d)/k
    a=F(isqrt(v*10**24//1)+1,10**12)
    assert a*a>=v
    risk=(F(24,b*k)+(r+3*a)**2)/(d*d*(1-2*r))**2+F(2,10**6)
    print(j,d,'upper millionths',-(-risk*10**6//1))
    assert (risk<F(869,10**6)) == (c!=995)
