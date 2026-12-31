from fractions import Fraction as F
from math import comb
# Shifted finite differences cancel monomials on a uniform grid.
for n in range(1,21):
    assert all(sum((-1)**j*comb(n,j)*F(j,n)**l for j in range(n+1))==0 for l in range(n))
print('discrete moment control through order 19')
# Real rational coordinates, both output quadratures.
for i in range(-5,6):
    for j in range(-5,6):
        if i*i+j*j>25: continue
        x,y=F(i,5),F(j,5)
        a,b=F(3,5),F(4,5)
        for r,s in [(x,y),(y,-x)]:
            plus=((b+a*r)**2+(a*s)**2)/2
            minus=((b-a*r)**2+(a*s)**2)/2
            assert plus-minus==2*a*b*r
            assert plus+minus<=1
print('split pilot quadratures exact on rational disk grid')
