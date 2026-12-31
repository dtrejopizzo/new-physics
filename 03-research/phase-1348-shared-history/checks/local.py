from fractions import Fraction as F
from math import comb
for b in range(1,33):
    for e in (F(0),F(1,64),F(1,4),F(1,2),F(1)):
        p=[comb(b,k)*e**k*(1-e)**(b-k) for k in range(b+1)]
        q=sum(t*(k//2) for k,t in enumerate(p))
        assert q==b*e/2-(1-(1-2*e)**b)/4
        mass=b*e*(1-(1-e)**(b-1))
        assert 2*q<=mass<=3*q
        assert sum(t*(k//2-q)**2 for k,t in enumerate(p))<=mass
        if b in (1,2,4,8,16,32) and e==F(1,2):
            print('width',b,'expected pairs',q,'per launch',q/b)
for j in range(1,9):
    u=F(j,64)
    k=F(3,8)
    assert k/(1+u)>=F(1,3) and (k/(1+u))*(1+u)==k
