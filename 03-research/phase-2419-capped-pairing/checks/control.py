from fractions import Fraction as F
from itertools import product
for d in range(1,11):
    assert F(1,8*d)<=F(1,4*d)
    signs=list(product((-1,1),repeat=d))
    for i in range(d):
        for j in range(d):
            assert sum(e[i]*e[j] for e in signs)==len(signs)*(i==j)
    a=list(range(1,d+1))
    c=a[::-1]
    total=sum(sum(sum(x*y for x,y in zip(e,v))**2 for v in (a,c))**2 for e in signs)
    assert total<=3*2**d*sum(x*x for x in a+c)**2
assert F(2**32,16**16)*81==F(81,2**32)<1
print("Dimensions 1 through 10 and median factor passed")
