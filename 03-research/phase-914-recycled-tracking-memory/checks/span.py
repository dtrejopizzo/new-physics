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
m=F(533,1000)
assert lower/cos(hi/7,4)>m
P=1000
B=2000
n=80
sigma=F(15,100000)
delta=F(16,3)*(P+11)*121*F(22,7)**4/(P+1)**5
v=(F(72,100)-m*m)/(n*m*m)
risk=2*v+F(7,2)*(n*sigma)**2+v*F(B+n+1,2)*sigma+sigma**2*sum(i*i for i in range(n+1,B+1))/(2*(B-n))+7*B*delta/m
score=F(B-n,B)*(m-F(54,100)*risk)
print('levels',P,'pilots',n*50,'lower millionths',score*10**6//1)
assert score>F(481,1000)
