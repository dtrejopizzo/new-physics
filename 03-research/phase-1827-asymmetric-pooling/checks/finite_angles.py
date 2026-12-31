"""Exact gauge identities, ordering law and branch constants."""
from fractions import Fraction as F
from itertools import permutations
from math import prod
weights=[F(1),F(1,2),F(1,10**60),F(1)]
n=len(weights)
def chance(order):
    return prod(weights[i]/sum(weights[j] for j in order[k:])
                for k,i in enumerate(order))
law={o:chance(o) for o in permutations(range(n))}
assert sum(law.values())==1
for i,a in enumerate(weights):
    for j,b in enumerate(weights):
        bias=sum(p*((o.index(i)<o.index(j))-(o.index(j)<o.index(i)))
                 for o,p in law.items())
        assert bias==(a-b)/(a+b)
        assert bias/2+b/(a+b)==F(1,2)
print('ordered gauge checked',len(law),'orders',n*n,'entries')
assert (48*F(11,7))**2*2<108**2
eta=F(4,5)
coef=108*2*F(5,2)/eta
assert coef==675
rates=[0,0,F(25,72),F(5,6),1]
for k,j in enumerate(rates):
    assert j<=F(5*k,18)
assert F(2,3)*rates[3]==F(5,9)
print('singleton root coefficient',coef,'benchmark',F(5,9))
