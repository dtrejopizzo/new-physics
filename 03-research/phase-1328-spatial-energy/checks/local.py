from fractions import Fraction as F
from itertools import product
# Unscaled Y = 2 Omega - id, with 4 P=4 Omega and 4 B=id+2 Omega
for i,j,k,l in product(range(2),repeat=4):
    omega=F(int(i==j and k==l),2)
    ident=int(i==k and j==l)
    assert omega-(ident+2*omega)/4==(2*omega-ident)/4
for n in range(1,101):
    # normalized amplitudes from a rational point on the unit circle
    t=F(1,4*n)
    a=(1-t*t)/(1+t*t)
    b=2*t/(1+t*t)
    p=b*b
    assert a*a+p==1 and p<=F(1,2)
    gap=((a+b)**2-1)/16
    assert gap==a*b/8 and p/128<=gap**2<=4*p
print('16 matrix entries; 100 normalized amplitude pairs and square-root estimates')
