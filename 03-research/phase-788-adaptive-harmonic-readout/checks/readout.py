from fractions import Fraction as F
from itertools import product
n=0
for j in range(1,31):
    p=F(1,2**j)
    u=1-2*p
    m=(1-u*u)/4
    for a,b in product(range(-2,3),repeat=2):
        x,y=p*a/4,p*b/4
        assert x*x+(u+abs(y))**2<=1
        B=x*x+y*y/(1-u*u)
        P=x*x+y*y
        S=(u*y/4)**2/(m*(1-m))
        assert P+4*S>=B
        assert B==P+(u*y)**2/(1-u*u)
        n+=1
print(n,'qubit metric and singlet comparisons OK')
# Unknown dark direction, blind Haar upper bound in units of optimal energy
for j in (4,8,16,32):
    e=F(1,2**j)
    ratio=2*e*(1-e)*j/(1-2*e)
    print('epsilon 2^-',j,'ratio upper millionths',-(-10**6*ratio//1))
