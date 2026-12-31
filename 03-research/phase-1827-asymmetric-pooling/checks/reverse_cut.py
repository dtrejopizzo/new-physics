"""Rational audit of mixed reverse entries and uniform bounds."""
from fractions import Fraction as F
flags=((F(3,5),F(2,3)),(F(2,5),-1))
def price(u,v,r):
    return (u+v)**2/(u+v/r)
for r,b in [(4,F(43,25)),(2,F(199,150))]:
    costs=[sum(price(F(u,25),F(v,25),r) for u,v in [(3,2),(10,0),(2,8)])]
    for x in [-1,1]:
        costs.append(F(2,5)+sum(p*price(F(1,5),F(2,5)*(1+l*x),r) for p,l in flags))
    assert max(costs)<=b
    print("ratio",r,"flag, minus, plus",*costs)
for i in range(-100,101):
    x=F(i,100)
    for r,n,d,k in [(4,1,1,F(2,9)*x/((1+2*x/9)*(1-x/3))),
                    (2,2,F(1,4),x/20/((1+x/3)*(1-x/2)))]:
        val=0
        for p,l in flags:
            u,v=F(1,5),F(2,5)*(1+l*x)
            val+=p*d*n*(u+v)*F(2,5)*l*(1+F(1,r))/(u+v/r)
        assert val==k
print("402 reverse entries OK")
lo,hi=F(9,40)*F(11,12)*F(8,9),F(9,40)*F(7,6)*F(4,3)
assert max(9-40*r+50*r*r for r in [lo,hi])<F(7,2)
charge=F(6,5)*F(7,2)*F(3,11)**2
terms=[(F(9,50),F(1,2)),(F(2,3),F(1,3)),(F(12,25),F(1))]
assert sum(c for c,h in terms)<F(133,100)
assert sum(c*h/3 for c,h in terms)<F(17,60)
margin=sum(c*(1-h*h) for c,h in terms)-charge-F(35,100)
assert margin>0
print("quadratic margin",margin)
