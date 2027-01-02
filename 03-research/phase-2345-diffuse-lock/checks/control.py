from fractions import Fraction as F
r=F(4,100)
assert (3*27+12*9)==3*63
assert F(1415,1000)**2>2
assert F(51,100)*F(1415,1000)+F(1700,10**6)/(r*r*316)<F(73,100)
floor=r*r/5*(1-2*100000*F(73,100)**2*r**4)
assert floor>F(23,100000)
assert F(113,100)**2<F(128,100) and F(283,100)**2>8
assert (F(59,100)*F(113,100)-F(4,100)*F(122,1000)*F(283,100))/F(61,100)**2>F(17,10)
assert F(3,8)*F(4,5)*F(999,1000)**11*F(59,100)>F(17,100)
print("100000-slot floor",floor,"direction inverse and mean checks OK")
