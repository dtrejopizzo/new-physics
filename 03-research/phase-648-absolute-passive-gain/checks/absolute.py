from fractions import Fraction as F
from math import isqrt
def floorroot(x):
    return F(isqrt(10**18*x.numerator//x.denominator),10**9)
a,b=F(23,100),F(27,100)
assert F(1,10)/(2*F(314,100)*F(8,10))<F(1,50)
assert 1/b>0 and 2*(1-b)*floorroot(2*a*(1-a))>F(866,1000)
assert F(708,1000)**2>F(1,2)
assert 30*F(22,7)*(1/floorroot(a)+1/floorroot(1-b))<310
assert F(158,1000)/2==F(79,1000)
# derivative gap on continuous neighborhood
assert F(866,1000)-2*F(3,100)>F(708,1000)+2*F(3,100)
print('joint lower floor per million',int(10**6*2*(1-b)*floorroot(2*a*(1-a))))
print('individual < .708; success gap > .079 at pi/4; pair energy < 310')
