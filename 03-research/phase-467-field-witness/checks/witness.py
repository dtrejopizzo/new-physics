from fractions import Fraction as F
from math import factorial
b=F(1,10)
assert (1+2*b/(1-b))**2<2
assert 2+2*b+b/(2*(1-b)**2)<4
assert sum(F(3)**j/factorial(j) for j in range(11))>20
assert (F(14142,10000)-F(2,999))**2>F(199,100) and F(14142,10000)**2<2
assert 7*F(199,100)/4>3
for m in (10,100,1000,10000):
    print('inverse power',m,'necessary',-(-81*m//1600),'sufficient',(7 if m>=1000 else 24)*m)
