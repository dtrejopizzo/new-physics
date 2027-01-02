from fractions import Fraction as F
from math import factorial,comb
def exp_lower(x):
    return sum(F(x**i,factorial(i)) for i in range(60))
pi=F(22,7)
assert 2**64<16*comb(64,32)
assert F(63,64)**64>F(1,4)
assert 512*pi<41**2
assert 64*pi*41+F(41**3,2)<43000
assert 4*F(11,4)**16/2**32<1
assert 128*pi*F(11,4)**16/2**31+F(1,2)<43000
assert 43000+68*pi*41<52000
assert F(96,100)*(1-1/exp_lower(6))-F(2,2**31)>F(95,100)
q=(1-F(1,10**8))*(1-1/exp_lower(32))*(1-F(1,2**63))**2
assert q>(1-F(101,10**6)**2/2)**2
D=F(414,10**6)
P=12*D/(F(1,4)-D)
def parts(u):
    b=1-u/2
    return b*b/2,u**4/(64*b*b)
def ratio(i):
    a,c=parts(F(i,1000))
    b,_=parts(F(i+1,1000))
    x=b+c
    return (F(99,100)**4*x*x/(x+F(1,25))-P)/(a-c+P)
m=min(ratio(i) for i in range(950,1000))
print('50 intervals',m)
assert m>F(112,100)
