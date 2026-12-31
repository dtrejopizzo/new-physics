from fractions import Fraction as F
from math import factorial,isqrt
b=F(1,10000)
x=F(3,2)
assert sum(x**i/factorial(i) for i in range(12))+x**12/factorial(12)/(1-x/13)<F(9,2)
assert sum(F(6)**i/factorial(i) for i in range(16))>400
assert F(3,2)*3000/(3*(3000**2-30**2))<F(1,5000)
high=30*260*F(1,5000)**2+F(1,400)
assert F(1,11)-high>F(8,100)
def up(x):
    return F(isqrt(x.numerator*10**16//x.denominator)+1,10**8)
for N in (100000,120000,140000,150000):
    tv=sum(up(N*b/(2*(1-b)))*(up(F(1,d))+b/(1-b)) for d in (11,256))
    print(N,-(-tv*10**6//1),int((1-tv)*500000))
    if N<=120000: assert tv<F(9,10)
