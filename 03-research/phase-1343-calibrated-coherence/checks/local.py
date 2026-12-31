from fractions import Fraction as F
from math import comb
for m in (1,3,16,63):
    for p in (F(0),F(1,1000),F(1,3),F(1)):
        mass=[comb(m,h)*p**h*(1-p)**(m-h) for h in range(m+1)]
        assert sum(mass)==1
        assert sum(b*((h+1)/m)**2 for h,b in enumerate(mass))<=2*(p+F(1,m))**2
        assert sum(b*(m*p/(h+1))**2 for h,b in enumerate(mass))<=2
for t in (4,16,64):
    n=t**4
    p=F(1,t**3)
    z=p/2
    assert n*z*z/p==F(t,4) and n*z*z==F(1,4*t*t)
    print(n,'rare',n*z*z/p,'diffuse',n*z*z)
print('binomial second moments OK')
