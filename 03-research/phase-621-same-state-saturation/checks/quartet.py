from fractions import Fraction as F
from math import factorial
# Rational brackets via squaring, at theta=pi.
r=F(707,1000)
assert r*r<F(1,2)<F(708,1000)**2
p=F(19,20)*(1-F(1,256)**2)
assert p*p*2*r*(1+F(199,200))-F(16,100)-F(4,1000)>F(23,10)
dc=(F(1,20)+F(1,1000)+F(1,256)**2+F(1,20000))/F(19,20)
assert 2*dc/F(98,100)<F(12,100)
assert sum(F(125,8)**j/factorial(j) for j in range(40))>4000000
# Exact field Q(sqrt(2)), probability and slope pairs at the center.
def mul(u,v):
    a,b=u
    c,d=v
    return a*c+2*b*d,a*d+b*c
def div(u,v):
    a,b=v
    x,y=mul(u,(a,-b))
    return x/(a*a-2*b*b),y/(a*a-2*b*b)
for i in (0,1):
    for j in (0,1):
        acc=(0,0)
        for x in (-1,1):
            for y in (-1,1):
                prob=(F(1,4),F(x*y*(-1)**(i*j),8))
                slope=(F(-x*(1-i),8),F(-y,16))
                acc=tuple(a+b for a,b in zip(acc,div(mul(slope,slope),prob)))
        assert acc==(F(1,4),0)
        print(i,j,'F',acc[0])
print('finite: population CHSH > 2.30, angle error < 0.12')
