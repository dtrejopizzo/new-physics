from fractions import Fraction as F
from math import factorial
n=4000
r=F(88,100)
def tail(x):
    z=2*r*x-x*x
    b=F(928,100)+3*F(1,4) if x<=F(3,100) else F(928,100)+3*F(2,5)
    assert z<=(F(1,4) if x<=F(3,100) else F(2,5))**2
    e=n*z/(2*b)
    return 2/sum(e**k/factorial(k) for k in range(64))
u=F(3,100)
v=F(9,100)
print("tails below 1e-4 and 1e-11 checked below")
assert tail(u)<F(1,10000)
assert tail(v)<F(1,10**11)
assert (F(96,100)-u)==F(93,100)
loss=F(2)*F(1856,100)/n/r
risk=(F(24,39500)+12*(F(4,100)+loss)/6500+F(36,10000)*tail(u)+4*tail(v))/F(93,100)**2
print('slots',2*(4000+6500+39500),'risk below',"0.00082 verified below")
assert risk<F(82,100000)
