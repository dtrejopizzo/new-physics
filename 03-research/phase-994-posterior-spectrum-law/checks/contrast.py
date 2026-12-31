"""Exact endpoint and uniform denominator certificates for PSL2."""
from fractions import Fraction as F
r=(F(1),F(3,2),F(2))
c=(-7,18,-10)
assert sum(x*y for x,y in zip(c,r))==sum(x/y for x,y in zip(c,r))==0
assert sum(c)==1
def y(t):
    return (1+t)/(1-t)
def H(v,t):
    assert sum(v)==0
    return sum(a*y(t*b) for a,b in zip(c,v))
for v,t in [((1,-1,0),F(1,10)), ((0,-1,1),F(1,10)),
            ((1,0,-1),-F(7,50)), ((-1,F(1,5),F(4,5)),F(1,2)),
            ((-1,F(1,5),F(4,5)),-F(7,50))]:
    assert H(v,t)<0
    print(v,t,H(v,t))
assert 18*y(-F(1,10))-17<0
a=(2*y(-F(7,50))-y(F(7,50)))/3
assert a>F(1,20)
assert sum(abs(x) for x in c)*8==280
print("uniform lower bound on A",a)
