from fractions import Fraction as F
from math import factorial
for k in (2,4):
    assert F(factorial(k),4**k)<=1
for p in (F(1,64), F(1,128)):
    for s in (F(1), F(1,32)):
        for lam in (F(0), F(1,2), F(1)):
            def energy(w,c):
                return sum(2*(w*c/4)**2/(w/2) for _ in range(2))
            hidden=energy(s,p*lam)
            flagged=energy(s*p,lam)
            assert hidden==s*(p*lam)**2/2==p*flagged
            print(p,s,lam,hidden,flagged)
