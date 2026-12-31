from fractions import Fraction as F
from math import comb,isqrt
a=F(2,5)
g=F('.992')
I=a*a/(g*(1-a*a*g))
h=I*(1-g)**2/8
lower=sum(comb(200000,k)*(-h)**k for k in range(4))
assert lower>F('.735')
print('fresh relative floor ppm',int(lower*10**6))
D=F('.000802')
c=F('.399198')
assert (c-D)**2<=a*a*g and c+D==a
V=F(290399,80000)/25
R=F('.004')**2
w=F('.29')
for n,error in [(90000,'.004'),(95000,'.005'),(100000,'.006')]:
    delta=F(error)**2
    A=w*w*(V+delta)/n+(1-w)**2*D**2
    root=F(isqrt(A.numerator*10**32//A.denominator)+1,10**16)
    ratio=25*(root+w*F(3,2)*delta)**2/R
    print(n,error,'upper ppm',-(-ratio//F(1,10**6)))
    assert ratio<lower and ratio<F('.734')
for k in range(5):
    assert (k-2)%5==0 if k==2 else (k-2)%5!=0
assert F(22,5500)==F('.004')
