from fractions import Fraction as F
from math import isqrt
def exp_lower(x):
    v=F(1)
    for k in range(32,0,-1):
        v=1+x*v/k
    return v
# Uniform upper Riemann bound by exact cell masses, monotone loss.
r=2048
z=F(0)
for i in range(r//2):
    u=F(i,r)
    w=F(2*i+1,r*r)/exp_lower(28*u*(1-u))
    z+=F(-(-w*10**12//1),10**12)
z+=F(3,4)/exp_lower(F(7))
# upper exponential by majorizing the remainder after degree 32
v=F(27,5)
import math
top=exp_lower(v)+v**33/math.factorial(33)/(1-v/34)
assert z*top<1
g=F(854,1000)
assert (4*g-2)**2>=2
c=g*g+(1-g)**2
a=F(251,1000)
assert F(536,2*(2*536-1))<=a
assert 2*a/3 < F(1,5)
info=a*c*(F(1,6)-F(2,45))+a*a/(1-a)/15+F(1,2**20)
p=F(314,100)
beta=F(2,9)
L=F(299)
tail=1/(4*p*p*beta**3*L**3*(1-1/(16*beta**2*L**2))**2)
def up(x):
    return -(-x*10**6//1)
print('laplace ceiling',up(z))
for bins in (9,45,90):
    e=3*bins*tail
    tv=e+F(isqrt(e.numerator*10**12//e.denominator)+1,10**6)
    risk=(v-bins*info)/14-2*tv
    print(bins,up(bins*info),up(tv),int(risk*10**6))
    assert risk>F(14,100)
