from fractions import Fraction as F
from itertools import product
for d in range(1,11):
    a=list(range(1,d+1))
    c=a[::-1]
    total=0
    for e in product((-1,1),repeat=d):
        total+=sum(sum(x*y for x,y in zip(e,v))**2 for v in (a,c))**2
    assert total<=3*2**d*sum(x*x for x in a+c)**2
for x,y in product(range(21),repeat=2):
    l,r=F(x,20),F(y,20)
    assert min(l/2-l*r/4,r/2-l*r/4,(1-l/2)*(1-r/2))>=l*r/4
assert F(192,32**3)+F(1,32)<(F(1,4)-F(1,32))/2
print("10 fourth moments, 441 cell floors and entropy margin passed")
