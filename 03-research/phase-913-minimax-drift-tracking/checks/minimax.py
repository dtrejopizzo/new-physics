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
n=28
b=2500
sigma=F(15,100000)
V=v/(n*F(53,100)**2)
U=(4*n*v+3*n*(n-1)*v*v)/(n*F(53,100))**4
tail=2*(n*sigma/F(8,100))**2
d=V/2+3*U/2+V*sigma*(b+n+1)/2+sigma**2*sum(i*i for i in range(n+1,b+1))/(2*(b-n))+tail
assert sum(F(2*8500**2,121*b)**j/factorial(j) for j in range(41))>2*(3*b*10**6)**2
score=F(b-n,b)*(m-F(54,100)*d)-F(1,10**6)
assert score>F(482,1000)
print('paid attempts',40*n,'lower millionths',score*10**6//1)
