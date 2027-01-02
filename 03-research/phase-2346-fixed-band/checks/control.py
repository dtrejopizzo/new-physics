from fractions import Fraction as F
lo,hi=F(999,1000),F(1001,1000)
r=F(399,10000)
assert hi*r<F(4,100)
assert F(51,100)**2*(3*hi**4-2*lo**2+1)<F(53,100)
floor=lo**2*r*r/5*(1-2*100000*F(53,100)*r**4)
assert floor>F(23,100000)
a,b=F(113,100),F(283,100)
assert a*a<F(128,100) and b*b>8
assert (F(59,100)*(a-b*F(104,100000))-F(41,1000)*F(122,1000)*b)/F(61,100)**2>F(17,10)
print("lottery floor at 100000",floor,"physical direction factor > 1.7")
