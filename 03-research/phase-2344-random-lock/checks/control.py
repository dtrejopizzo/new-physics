from fractions import Fraction as F
from math import factorial
p=F(12,100)
def variance(n):
    return (1/((n+1)*p)+3/((n+1)*(n+2)*p*p))/F(175,136)**2+F(1,10**12)
assert (1-p)**300<F(1,10**12)
assert variance(100000)<F(51,10**6)
assert variance(11800)<F(428,10**6)
assert 100000-7*800==8*11800==94400
assert 3*F(22,7)/1600<F(6,1000)
r=F(4,100)
lock=(F(84,100)*r*r+F(51,10**6)+(F(11,100)*r+F(47,100000))**2)/(1-p*p)+F(1600000,10**24)
switch=((F(6,10)*r+F(4,10)*F(8,1000))**2+F(4,10)**2*F(428,10**6)*(F(100,288)+F(400,128)))/(1-p*p)+F(16*94400,10**24)
assert lock<F(145,100000)<r*r
assert switch<F(1,1000)==F(5,6)*F(3,4)*r*r
x=F(94400,8)*F(23,1000)**2
assert sum(x**i/factorial(i) for i in range(21))>500
rows=[[3]+[sign*4*(i==j) for i in range(4)] for j in range(4) for sign in (-1,1)]
for i in range(5):
    for j in range(5):
        assert sum(a[i]*a[j] for a in rows)==((72 if i==0 else 32) if i==j else 0)
print("uniform upper",lock,"scheduled upper",switch,"tail exponent",x)
