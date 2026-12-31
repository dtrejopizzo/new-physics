from fractions import Fraction as F
from math import factorial
p=F(3,100)
assert F(22,14)**2*(1+p*13**2)<16
assert F(17,100)**2<p*(1-p)<F(18,100)**2
tv=8*100000*F(18,100)/factorial(10)
assert F(17,100)*(1-tv)>F(16,100)
# Diagonal two-mode thermal occupancy check for adding into a superposition
for i in range(5):
    for j in range(5):
        x,y=F(i,4),F(j,4)
        z=(2-x-y)/2
        assert (1-x)*(1-y)/2+((1-x)*y+x*(1-y))/2==z*x+(1-x)**2/2
print('thermal two-mode diagonal identity and unit aperture lower risk >0.16')
