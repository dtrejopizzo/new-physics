from fractions import Fraction as F
from itertools import combinations
cycle=['12','34','15','23','45']
for i,x in enumerate(cycle):
    assert not set(x)&set(cycle[(i+1)%5])
    assert sum((-1)**j*((i==j)+(i==(j+1)%5)) for j in range(5))==2*(i==0)
pairs=list(map(set,combinations(range(5),2)))
for a,c in combinations(pairs,2):
    l=len(a-c)
    assert [(i,j) for i in range(l+1) for j in range(l+1) if (j-i-l)%5==0]==[(0,l)]
for j in range(1,50):
    s=F(j,100)
    assert (1-s)*(2*s+F(1,2))>=F(1,2)
assert F(1,2)+F(1,14)==F(4,7)
print("5 cycle columns, 45 endpoint filters, 49 budget checks and pilot exponent passed")
