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
m=F(532,1000)
assert lower/cos(hi/7,4)>m
assert m*(1-F(8,100)**2/2)>F(53,100)
v=F(72,100)-m*m
n=80
V=v/(n*F(53,100)**2)
U=(4*n*v+3*n*(n-1)*v*v)/(n*F(53,100))**4
D=F(6,10)*V+2*U/F(49,100)
sigma=F(15,100000)
def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(41))
tail=4/exp_lower(F(1,1000)**2/(2*sigma**2))
d=D+2500*sigma*V+sigma**2*sum(i*i for i in range(81,2501))/(2*2420)+tail
assert 2*(2500*3*10**6)**2 < exp_lower(F(2*8500**2,121*2500))
score=F(2420,2500)*(m-F(54,100)*d)-F(1,10**6)
print('paid pilots',40*n,'lower millionths',score*10**6//1)
assert score>F(48,100)
