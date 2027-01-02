from fractions import Fraction as Q
from math import factorial
def exp_lower(x):
    return sum(x**k/factorial(k) for k in range(21))
n,m=55000,15000
assert n+3*m==100000
lo,hi=Q(707,1000),Q(708,1000)
assert lo**2<Q(1,2)<hi**2
s=lo*Q(97,100)*Q(98,100)**4
assert s>Q(63,100)
t,h,c=Q(16,1000),Q(30,1000),Q(33,1000)
p=4/exp_lower(n*t*t/2)+12/exp_lower(m*h*h/2)+4/exp_lower(c*c/(2*(Q(1,n)+Q(1,m))))
assert p<Q(5,100)
# ||delta M||_F <= 2h by tight frame
assert 2*c*c < (Q(83,1000)*(s-2*h))**2
assert s*Q(9,10)-2*t>Q(1,2)
print('attempts',n+3*m,'slope > 0.63, radius < 0.083, simultaneous failure < 0.05')
print('signed patterns',[(x,y,1-2*x*y,1-2*(1-x)*(1-y)) for x in range(2) for y in range(2)])
