from fractions import Fraction as F
from itertools import product
from math import prod,comb
words=list(product(range(2),repeat=4))
a=F(2,5)
def prob(x,y):
    return prod(a*(i+j) if k else 1-a*(i+j)
                for i,j,k in zip((1,1,0,0),x,y))
def test(w):
    weights=[(1-w)/16+w*(sum(x)==4) for x in words]
    assert min(weights)>=0 and sum(weights)==1
    out=[sum(t*prob(x,y) for t,x in zip(weights,words)) for y in words]
    assert sum(out)==1
    means=[sum(t*prod(x[:i]) for t,x in zip(weights,words)) for i in (1,2)]
    return out,means[1]-means[0]**2
ref=test(F(0))[0]
for w in [F(-1,15),F(0),F(1,2),F(1)]:
    out,cov=test(w)
    assert cov==w*(1-w)/4
    for k in range(5):
        ratios={b/c for b,c,y in zip(out,ref,words) if sum(y)==k}
        assert len(ratios)==1 and min(ratios)>0
        if k==2:assert ratios=={1}
    print('weight',w,'covariance',cov)
# Full charge inversion: columns conditional on bath count
M=[[sum(prob(x,y) for x in words if sum(x)==r for y in words if sum(y)==k)/comb(4,r)
    for r in range(5)] for k in range(5)]
det=F(1)
for i in range(5):
    det*=M[i][i]
    for j in range(i+1,5):
        t=M[j][i]/M[i][i]
        M[j]=[x-t*y for x,y in zip(M[j],M[i])]
assert det==a**10
print('charge determinant',det)
