from itertools import product,combinations
from fractions import Fraction as F
from math import prod
n=9
for p in map(F,['1/100','1/5','1/2']):
    weights={}
    for b in product(range(2),repeat=n):
        k=sum(x!=y for x,y in zip(b,b[1:]))
        weights[b]=p**k*(1-p)**(n-1-k)/2
    q=lambda d:(1+(1-2*p)**d)/2
    count=0
    for m in range(1,5):
        for indices in combinations(range(n),m):
            a=sum(v for b,v in weights.items() if all(b[i] for i in indices))
            assert a==F(1,2)*prod(q(j-i) for i,j in zip(indices,indices[1:]))
            assert 2*a>=q(F(n,m).__ceil__())**m
            count+=1
    print(p,count)
for k in range(1,41):
    mgf=sum(F(3,4)**j for j in range(1,k+1))+F(3,4)**k
    assert mgf<3
print("40 capped geometric moments passed")
