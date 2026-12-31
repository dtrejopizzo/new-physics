from fractions import Fraction as F
from itertools import product
# Check the coordinate bound for every supported discrete three-point coupling
# on the quarter grid lying in a common width 1/2 bin of X/K + g.
pairs=list(product([F(i,4) for i in range(5)],repeat=2))
weights=[F(1,6),F(1,3),F(1,2)]
best=0
count=0
for row in product(pairs,repeat=3):
    z=[x+y for x,y in row]
    if max(z)-min(z)>F(1,2):continue
    def mean(v):return sum(a*b for a,b in zip(weights,v))
    def var(v):return mean([a*a for a in v])-mean(v)**2
    x,y=zip(*row)
    cov=mean([a*b for a,b in row])-mean(x)*mean(y)
    assert 4*cov==var(z)-var([a-b for a,b in row])
    assert cov<=F(1,64)
    count+=1
    best=max(best,cov)
assert best==F(1,64)
print('local triples',count,'largest covariance',best)
assert 2*F(22,7)*3<25
for d in [2,3,8]:
    scale=F(3,4)
    off=(1-scale**2)/(12*d)
    assert off>0
    m=4
    print('dimension',d,'alphabet',m**d,'cross covariance',off,
          'lower',scale**2/(400*m*m),'upper',F(3,8*m*m))
