from fractions import Fraction as F
from math import isqrt
k=6790
p=F(199,200)**4/2
z=F(53,50)
f=1-p+p/z
fail=2*z**3000*(p*f/(1-(1-p)*f))**(k//2)
print('shortage upper trillionths',-(-fail*10**12//1))
assert fail<F(1,10**6)
for j,n in [(0,110),(50,200),(100,500)]:
    a=(1-F(1,n))**2
    u=F(j,2*k)
    v=1-a*a
    r=(isqrt(v*10**24//6000)+1)*F(1,10**12)
    assert r*r>=v/6000
    risk=(F(24,5*k)+v/k+(u+3*r+(1-a)**2/4)**2)/(a*a*(a-u))**2+F(3,10**6)
    print(j,n,'upper millionths',-(-risk*10**6//1))
    assert risk<F(869,10**6)
