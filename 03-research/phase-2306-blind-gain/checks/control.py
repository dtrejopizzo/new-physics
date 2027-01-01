from fractions import Fraction as F
from itertools import product
for p in (F(1,4),F(1,8),F(1,16)):
    for role in (0,1):
        mean=cross=F(0)
        for a,b in product((0,1),repeat=2):
            prob=lambda x:p if x else 1-p
            gains=[F(1),F(1,2) if a else F(3,4)]
            inc=[g*(int(x==role)/prob(role)-1) for x,g in zip((a,b),gains)]
            mean+=prob(a)*prob(b)*sum(inc)
            cross+=prob(a)*prob(b)*inc[0]*inc[1]
        assert mean==cross==0
    assert (1-p)+p/2>=F(1,2)
    assert (1-p)/(1-p)!=p/2/p
assert 2-6//2==-1
assert sum(F(w)*k**4 for w,k in zip((F(3,2),-F(3,5),F(1,10)),(1,2,3)))==0
print('six adaptive moment pairs, three role leaks and two scale identities')
