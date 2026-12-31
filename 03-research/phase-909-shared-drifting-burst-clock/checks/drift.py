from fractions import Fraction as F
from math import factorial
def atan(d,n):
    return sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(n))
lo,hi=F(314159,100000),F(314160,100000)
assert lo < 16*atan(5,8)-4*atan(239,9)
assert hi > 16*atan(5,9)-4*atan(239,8)
def cos(x,n):
    return sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(n))
upper=F(54,100)*cos(lo/19,5)*cos(lo/7,5)
c=cos(hi/21,4)
d_upper=(hi/21)**2/(21*c)
lower=F(4,5)*F(899,1000)*cos(hi/7,4)*(3*c-d_upper)/4
assert upper<F(48,100)<lower
N=100000
x=F(2*8500**2,121*N)
assert sum(x**k/factorial(k) for k in range(30))>140000
assert 8520-8500>=11 and 8525+8500+1<=17034
sigma=F(15,100000)
score=lower*(1-F(1,70000))*(1-(N+1)*sigma**2/4)
assert score>F(48,100)
assert 10000**2*sigma**2/2==F(9,8)
assert sum(F(9,8)**k/factorial(k) for k in range(6))>3
assert (9999+F(N-9999,3))/N<F(4,10)
print('independent lower millionths',score*10**6//1)
print('persistent upper below 0.4')
