from fractions import Fraction as F
from math import factorial
b=F(1,10000)
def exp_upper(x):
    return sum(x**j/factorial(j) for j in range(8))+x**8/factorial(8)/(1-x/9)
assert exp_upper(F(13,20))<F(33,17)
assert exp_upper(F(1,2))<F(5,3)
assert sum(F(4**j,factorial(j)) for j in range(16))>50
x=F(22,7)*4/32
assert x/(1-x*x/2)<F(3,7)
low=(1-F(2,27))*F(3,16)*F(27,32)*(1-F(1,2)*(F(22,7)/64)**2)**2
high=F(9,196)+F(1,100)
assert low-high>F(8,100)
assert F(26,15)**2>3
assert (4*33*F(26,15)+b*8)/(1-b)**2<230
d=16384
delta=(8*b+b/(1-b)+b*b/(1-b)**2)/d
assert F(64,9)*8*100000*delta<F(56,100)**2
print("J lower and upper in outward thousandths",int(1000*low),-((-1000*high)//1))
print("sufficient normalized cap for hard family",230)
