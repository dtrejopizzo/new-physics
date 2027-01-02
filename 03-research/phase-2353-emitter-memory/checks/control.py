from fractions import Fraction as F
a,b=F(95,100),F(85,100)
assert (4*a*a+2*a*b+4*b*b)/10-F(9,10)**2==F(15,10000)
v=(F(100,288)+F(400,128))/(1290*F(175,136)**2)
s=F(45,100)
for l,limit in [(F(8,10),F(106,100000)),(b,F(1,1000))]:
    center=(l+a)/F(175,100)
    bias=F(6,100)*(F(16,1000)+(a-l)/F(175,100))+F(225,100000)
    square=((1-s*center)*F(4,100))**2+s*s*v
    from math import isqrt
    root=F(isqrt(square.numerator*10**16//square.denominator)+1,10**8)
    assert root**2>square
    risk=((root+s*bias)**2+F(8,20000)*F(4,100)**2)/(1-F(12,100)**2)
    assert risk<limit
    print(l,risk)
assert F(5,100)*(1-1/(1+94400*F(96,1000)**2/8))>F(49,1000)
