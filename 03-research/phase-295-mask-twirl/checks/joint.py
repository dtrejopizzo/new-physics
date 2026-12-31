from fractions import Fraction as F
from math import factorial
m,n=1500,27333
R2=F(89,16)
delta=F(1,10000)
g=F(32,1000)
assert 12*m+3*n==99999
assert F(23,10)**2<R2<F(24,10)**2
h=2*n*g*g/(3*R2)
b=m-1-F(4*n,3)*g/F(23,10)
assert b>=F(13,20)*m
# (1+x)exp(-.65x) maximum at x=7/13
def lower(x):return sum(x**i/factorial(i) for i in range(16))
assert (1+F(7,13))/lower(h+F(7,20))<F(4,100)
j=2*n*(g-F(24,10)*delta)**2/(3*R2)
assert 1/lower(j)+(m*delta)**2/2<F(49,1000)
print('Trials',12*m+3*n,'null < .04, miss < .049')
print('Exponents',h,j)
