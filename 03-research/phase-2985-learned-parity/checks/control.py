from fractions import Fraction as Q
from math import factorial
pi=Q(22,7)
u=Q(3,5)
a=pi**2*u**2/36
gap=Q(2,5)*(1-2*a)
assert gap>Q(32,100)
assert (pi**2*u**2/6)**2/15<(Q(18,100)*(1-a))**2
assert (pi**2*u**2/2)**2/180<Q(14,100)**2
sin=(Q(18,100)+Q(14,100))/gap/30
assert sin<Q(1,30)
def lower(x):
    return sum(x**j/factorial(j) for j in range(21))
h,t=Q(29,1000),Q(16,1000)
fail=12/lower(15000*h*h/2)+4/lower(55000*t*t/2)
assert fail<Q(1,20)
scale=Q(997,1000)*Q(98,100)**3*Q(707,1000)/2
for L in [Q(913,1000),Q(838,1000),Q(741,1000)]:
    floor=scale*(L-2*sin)**2
    rad=Q(1415,1000)*(h+t)/(floor-Q(1415,1000)*h)
    print('tag lower',L-2*sin,'radius upper thousandths',int(1000*rad)+1)
