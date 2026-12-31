from fractions import Fraction as F
from itertools import product
from math import isqrt

for x,y in product((F(1,5),F(2,5),F(4,5)),repeat=2):
    for a,b in product((F(1,6),F(5,6)),repeat=2):
        value=sum((2*i-1)*(2*j-1)*(a+x*i)*(b+y*j)
                  for i,j in product(range(2),repeat=2))
        assert value==x*y
for u,v,x,y in product((F(1,4),F(1,2),F(3,4)),repeat=4):
    assert (u*u*y*y+x*x*v*v)/2-u*v*x*y==(u*y-x*v)**2/2
print("mixed difference and squared mismatch OK")
def count(p,h):
    return sum(max(0,p//i-i) for i in range(1,h+1))
for p0 in range(2,1001):
    h0=isqrt(isqrt(p0))
    for r in range(1,41):
        p=max(2,p0//r)
        h=max(1,h0//r)
        assert 8*r*r*count(p,h)>=count(p0,h0)
print("cap comparisons",999*40)
for n in range(4,10):
    for t in product((0,1),repeat=n):
        e=sum((x-y)**2 for x,y in zip(t,t[1:]))
        for h in range(1,n):
            assert sum((x-y)**2 for x,y in zip(t,t[h:]))<=h*h*e
print("binary jump paths",sum(2**n for n in range(4,10)))
for d in (F(1,100),F(1,10),F(1,4)):
    x=F(1,2)
    assert (x+d)**2-(x-d)**2==2*d
    print("power step",2*d,"risk floor",(d*d/(x*x+d*d))**2)
