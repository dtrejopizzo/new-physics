from fractions import Fraction as Q
from itertools import product
p=Q(2,3)
b=Q(1,48)
assert p+5*(b+b*b)<=Q(5,6)<p+10*b
assert b*b/7==Q(1,16128)
spectra=((Q(1,2),Q(1,2),0),(Q(2,3),Q(1,6),Q(1,6)))
for a in spectra:
    assert sum(a)==1 and sum(x*x for x in a)==Q(1,2)
for j in range(1,101):
    e=Q(2*j,1500)
    assert (1-4*e)/3>=Q(1,7)
    assert 3*e/2<Q(1,4)
    assert p*Q(2,3)*(6*e/5-e)==4*e/45
n=0
for r in range(1,5):
    weights=[Q(2*j,r*(r+1)) for j in range(1,r+1)]
    assert sum(weights)==1
    for d in product(range(9),repeat=r):
        h=sum(x*Q(y,8)*(p+1-p)**2 for x,y in zip(weights,d))
        removed=sum(p*x*Q(y,8) for x,y in zip(weights,d))
        assert removed==p*h
        n+=1
print('purity 1/2; 100 budgets;',n,'weighted deletions')
