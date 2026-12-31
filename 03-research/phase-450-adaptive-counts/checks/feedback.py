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
W=a*c
H=c*(a*a/(1-a)+F(1,2**20))
t=F(17,20)
assert t*g*2*a<F(3,8)
k=1/(2*(1-F(3,8)/3))
b=t-k*t*t
u=W+H
assert u<1 and 1/(1+u)>b
# cubic upper log, optimize m on [0,1]
d=u-u*u/2+u**3/3
assert d>=2*b*W
J=d-b*W
first=a*c*(F(1,6)-F(2,45))+a*a/(1-a)/15+F(1,2**20)
print('conditional nats ceil',-(-J*10**6//1))
for B in (9,18,24,25,26,27,30,90):
    risk=(v-first-(B-1)*J)/14
    print(B,max(0,int(10**6*risk)))
