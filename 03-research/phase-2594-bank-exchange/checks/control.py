from fractions import Fraction as F
from itertools import product
for e in (F(1,10),F(4,5),F(1)):
    a=F(2,3)
    for c in (-1,0,1):
        # unconditional odd joint port probabilities after sign correction
        rows=[(x,y,(1+x*y*a*c)/8) for x,y in product((-1,1),repeat=2)]
        assert sum(w*x*y*e for x,y,w in rows)==e*a*c/2
        even=sum((x-y)**2*e**(x+y)*(1-e)**(2-x-y) for x,y in product((0,1),repeat=2))/4
        s2=(sum(w*e for x,y,w in rows)+even)*e**2/2
        assert s2==e**3*(2-e)/4
        ratio=(e**3/8)**2/s2/(e**4/16)
        assert ratio==1/(e*(2-e))
    print(e,s2,ratio)
