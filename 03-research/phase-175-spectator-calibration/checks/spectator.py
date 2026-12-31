from fractions import Fraction as F
from math import isqrt
k=6790
p=F(199,200)**4/2
z=F(11,10)
fail=(1-p+p*z)**12900/z**(k+1)+(1-p+p/z)**12900*z**6000
assert fail<F(1,10**6)
for j,n in [(0,110),(50,200),(100,500),(155,20000)]:
    d=1-F(1,n)
    v=1-d**4
    u=F(j,2*k)
    a=(isqrt(v*10**24//6000)+1)*F(1,10**12)
    assert a*a>=v/6000
    risk=(F(24,5*k)+v/k+(u+3*a)**2)/(1-u)**2/d**12+F(3,10**6)
    print(j,n,'upper millionths',-(-10**6*risk//1))
    assert (risk<F(869,10**6)) == (j<155)
