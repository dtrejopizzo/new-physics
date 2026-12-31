from fractions import Fraction as F
from itertools import product
from math import comb,prod
p=F(4,5)
q=1-p
words=list(product((0,1),repeat=4))
def prob(a,b):
    return prod(p if i==j else q for i,j in zip(a,b))
u,v,o,l=words[3],words[12],words[0],words[15]
cross=local=affinity=angular=F(0)
for a in words:
    x,y,z,h=[prob(a,b) for b in (u,v,o,l)]
    cross+=x*y/(x+y)
    local+=x*y/(x+y+z+h)
    angular+=min(x,y)/2
    affinity+=(p*q)**2
assert affinity==(2*F(2,5))**4
assert cross>local and angular<=cross<=2*angular
print('overlap, crossed trace, local trace, crossed angular',affinity,cross,local,angular)
def counts(ps):
    return [sum(prod(t if i else 1-t for t,i in zip(ps,a)) for a in words if sum(a)==k) for k in range(5)]
def score(x,y):
    return sum(2*a*b/(a+b) if a+b else 0 for a,b in zip(x,y))
x=counts([p]*4)
y=x[::-1]
assert score(x,y)==2*cross
for ps in product((p,F(9,10),F(1)),repeat=4):
    a=counts(ps)
    assert score(a,y)<=score(x,y)
    assert all(sum(a[:j])<=sum(x[:j]) for j in range(6))
print('one-sided count grids',3**4)
