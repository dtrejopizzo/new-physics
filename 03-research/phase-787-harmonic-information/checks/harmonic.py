from fractions import Fraction as F
from itertools import product
# Rational points on the unit circle
circle=[((1-t*t)/(1+t*t),2*t/(1+t*t)) for t in (F(i,7) for i in range(-30,31))]
circle.append((F(-1),F(0)))
n=0
for (x,y),v in product(circle,[F(0),F(1,3),F(99,100),F(1)]):
    assert (v*y)**2<=2*v*v*(1+v*x)
    for a,b in circle:
        assert (x*a-y*b)**2+(x*b+y*a)**2==1
        n+=1
for k in range(1,21):
    r=F(1,2**k)
    for eps in [F(0),r**3,r**2,r,F(1,2)]:
        m=(eps+r*r)/2
        c=r*r/2
        J=c*c/(m*(1-m))
        scale=r**4/max(eps,r*r)
        assert scale/4<=J<=scale
        L=[c/m,-c/(1-m)]
        assert m*L[0]+(1-m)*L[1]==0
        assert c*(L[0]-L[1])==J==m*L[0]**2+(1-m)*L[1]**2
print(n,'rational angle comparisons and 100 dark binary score identities OK')
