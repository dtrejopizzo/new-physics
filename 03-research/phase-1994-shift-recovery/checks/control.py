from fractions import Fraction as F
from itertools import product
a,c=F(3,4),F(1,4)
x=F(51,100)
assert x*x+F(3041205735,12748189193)*(1-x)**2<F(1,3)
assert a/400<c*(x-F(1,2))
for n in range(2,10):
    w=[F(2**i,2**n-1) for i in reversed(range(n))]
    for d in (w,[a-c*w[0]]+[c*(u-v) for u,v in zip(w,w[1:]+[0])]):
        assert sum(abs(sum(u*v for u,v in zip(d,s))) for s in product((-1,1),repeat=len(d)))==2**len(d)*d[0]
    print(n,w[0],a-c*w[0])
