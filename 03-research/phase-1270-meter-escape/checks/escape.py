from fractions import Fraction as F
from math import comb
wraps=steps=0
for p in range(2,34,2):
    def wrap(x):
        return (x+p//2)%p-p//2
    for u in range(-p//2,p//2):
        for t in range(-2*p,2*p+1):
            assert t*(wrap(u+t)-u-t)<=0
            wraps+=1
        assert wrap(u)+wrap(-u)==(-p if u==-p//2 else 0)
for b in range(2,101):
    t=b//2
    w=F(1)
    for i in range(t,0,-1):
        w*=F(b-i,b-i+1)
        assert w==F(b-t,b-i+1) and 2*w>=1
        steps+=1
for m in range(2,66,2):
    assert sum(comb(m,k)*(2*k-m)**2 for k in range(m+1))==m*2**m
print(wraps,"wrap bounds,",steps,"contraction products, 32 binomial moments")
