"""Rational checks on moment completion, independent of spectral optimization."""
from fractions import Fraction as F
count=0
for b in (F(1,3),F(3,4),F(9,10)):
    for t in (F(1,2),F(1,4),F(1,8)):
        for g in (F(5,4),F(7,3)):
            # Unnormalized pair (t,bt) and zero-mode pair (x,1).
            x=1-t*t*b*(1-b)
            W=t*t+x*x
            fish=t*t*b*b+1
            assert fish==t*t*b+x
            assert W-fish==t*t*(1-b)**2+(x-1)**2
            assert g*t*t+x*x-fish==t*t*(g-1+(1-b)**2)+(x-1)**2
            prob=t*t*b*b/fish
            assert prob/b+(1-prob)*x==1
            assert fish*(prob/b**2+(1-prob)*x*x)==W
            count+=1
print(count,"rational posterior and moment completions passed")
