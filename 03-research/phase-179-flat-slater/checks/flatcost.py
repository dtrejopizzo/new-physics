from fractions import Fraction as F
from math import isqrt
b,k=20,1783
z=F(101,100)
q=F(199,200)**8
p=q/6
def mgf(x):
    assert (1-x)*z<1
    return x*z/(1-(1-x)*z)
def up(x):
    return F(-(-x*10**15//1),10**15)
assert up(mgf(p)*mgf(q)**b/z**28)**k*mgf(p)/z**(50000-28*k)<F(1,10**6)
for j,c in [(0,990),(5,995),(10,995),(15,999)]:
    d=F(c,1000)
    r=F(j,k)
    v=(1-d*d)/k
    a=F(isqrt(v*10**24//1)+1,10**12)
    assert a*a>=v
    risk=(F(24,b*k)+(r+3*a)**2)/(d*d*(1-2*r))**2+F(2,10**6)
    print(j,d,'upper millionths',-(-risk*10**6//1))
    assert (risk<F(869,10**6)) == (j!=10)
