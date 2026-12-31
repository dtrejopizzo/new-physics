from fractions import Fraction as F
from math import factorial
q=m=F(1,2)
def joint(q,m,h,z):
    return z*(1-q)*(q*m+(1-q)*h)
assert joint(q,m,F(28,100),F(64,100))==joint(q,m,m*m,F(6656,10000))
for z in (F(64,100),F(6656,10000)):
    assert F(3,5)<=z<=F(4,5)
near=100000*F(1,2)*F(7,93312)**2
assert near<F(3,10000)
q=F(1,5)
eta=F(9,10)
z=eta**2
e=F(85,10000)
margin=(6+q*q/2)*e
signal=eta**2*z*(1-q)**2/4
assert signal>2*margin
assert sum(F(100000*e*e)**k/factorial(k) for k in range(40))>800
print('TV ceiling',near,'test threshold',margin,'signal',signal)
