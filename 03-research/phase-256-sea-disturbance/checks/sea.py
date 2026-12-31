from fractions import Fraction as F
from math import factorial
# exp(8)>2500 and 3<pi<22/7
assert sum(F(8**i,factorial(i)) for i in range(20))>2500
eta=F(2499,2500)
a=(8*F(22,7)**2+320)/(2*3*64)**2
assert a<F('.00272')
p=eta-a
t=F(17,20)
A=(1-t*t)/(1+2*t+2*t*t)
e=(A+2-2*t)/4
assert 1-eta+a+e<F('.095')
assert (p*(1+t))**2*A>F('.477')**2
assert 4*F(22,7)<13 and 4+4*F(22,7)/10<F('5.26')
for i in range(101):
    z=F(i,100)
    for j in range(101):
        b=z*F(j,100)
        tau=z-b
        w=tau+2*b*(1-z)
        assert tau<=w<=max(z,F(1,2))
        assert 1-(w+3*tau)/4==1-z+b*(1+z)/2
print('10201 charge controls; sine loader: disturbance < 0.095, transfer > 0.477')
