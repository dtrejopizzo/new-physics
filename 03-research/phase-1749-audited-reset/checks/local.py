from fractions import Fraction as F
from math import factorial
for i in (0,1):
    for k in (0,1):
        # phase exponent in units pi/2, including conditional Z
        assert (-(i^k)+i+2*i*k)%4==(-k)%4
for j in range(101):
    x=F(j,200)
    # square after subtracting 3/4 from tangent
    assert (F(1,20)+F(6,5)*x)**2-x*(1-x)/4==(26*x-1)**2/400
t=F(99,100)*F(94,100)*(1-F(8,27*4**3)/(1-F(1,16))**2)
assert t>F(925,1000)
p=F(9,10)
s=F(99,100)
F4=p*s*(1+t)/2+(1-p)/2
F6=F4
score=(F4-F(1,500)-F(3,2)*F(1,200))/2
null=(F(4,5)+F(1,500))/2
threshold=F(17,40)
margin=min(score-threshold,threshold-null)
tail=2*100000*margin**2/F(5,2)**2
assert margin>0 and tail>16
assert sum(F(16**j,factorial(j)) for j in range(45))>8000000
assert 2*(2*(F4-F(1,500))-1)**2>F(13,10)
print('capture',t,'fidelity',F4,'null',null,'alternative',score,'tail exponent',tail)
