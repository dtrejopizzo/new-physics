from fractions import Fraction as F
from itertools import product
from math import factorial
L=F(17,24)
assert L**2>F(1,2)
for x in product((-1,1),repeat=6):
    z=1
    for j in range(3): z*=complex(x[2*j],x[2*j+1])
    assert z.real**2+z.imag**2==8
eta=F(19,20)
eps=F(1,1024)
pop=eta**3*(1-F(3,2)*24*eps)
noise=F(3,2)*F(1,40)
assert pop-noise>L+noise
assert sum(F(25,2)**k/factorial(k) for k in range(25))>200000
assert (noise+eta**3*36*eps)/eta**3 < F(8,100)-F(8,100)**3/6
print('population norm lower',pop,'error',noise,'gap over inflated null',pop-L-2*noise)
print('80000 trials, failure < 1/50000, angle < 0.08 radians')
