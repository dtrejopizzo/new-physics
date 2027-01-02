from fractions import Fraction as F
d=F(999,1000)
a,b=F(59,100),F(61,100)
l=F(175,136)
e=F(25,100000)
assert F(12,50000)/F(9999,10000)<e
floor=F(4,100)**2*(1-100000*F(8,100)**2*e**2/8)
assert floor>F(1599,10**6) and F(1,1000)<F(63,100)*floor
assert F(60547,100000)**2+F(4067,100000)**2<b*b
assert F(8,5)*d/(l*(1+b*b+F(2,1000)))>F(9,10)
assert F(19,10)/(l*(d*d+a*a-F(2,1000)))<F(11,10)
assert F(3,2)*F(1,10)*F(4,100)+F(5,2)*F(738,10**6)<F(8,1000)
print("hidden risk floor",floor,"tagged bias and linewidth margins OK")
