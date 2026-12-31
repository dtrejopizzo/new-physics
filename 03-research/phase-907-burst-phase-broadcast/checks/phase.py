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
lower=F(3,5)*F(899,1000)*cos(hi/21,4)*cos(hi/7,4)
assert upper<F(48,100)<lower
for m in range(1,32):
    for j in range(4):
        pairs=[(r+j//2,m-1-r+(j+1)//2) for r in range(m)]
        assert all(x+y==m-1+j and 0<=min(x,y)<=max(x,y)<=m+1 for x,y in pairs)
print('M9 upper in millionths (rounded up)',-((-upper*10**6)//1))
print('M10 lower in millionths (rounded down)',lower*10**6//1)
