from fractions import Fraction as F
from itertools import product
# Dimensionless angles in units of pi. Fold sine arguments back to [0,1/2].
for i in range(51,100):
    t=F(i,100)
    for j in range(50,i+1):
        l=F(j,100)
        x=2*l-t
        assert min(x,1-x)>=1-t
        assert (min(x,1-x)==1-t)==(j in (50,i))
for j in range(101):
    p=F(j,100)
    assert 1-2*(F(1,4)+(1-2*p)*F(1,4))==p
    assert F(1,2)*p*2==p
for n in range(1,7):
    for word in product(range(-2,3),repeat=n):
        odd=[j for j,x in enumerate(word) if x%2]
        if not odd:
            continue
        j=odd[-1]
        assert sum(word[j:])%2
print('half-gap comparisons',sum(i-49 for i in range(51,100)))
print('switch weight identities',101)
print('odd suffix checks through six acquisitions')
