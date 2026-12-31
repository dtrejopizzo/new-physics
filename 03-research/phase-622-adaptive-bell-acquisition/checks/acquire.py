from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(42))
e=F(4,25)
assert F(10,7)/10+F(8,900)<e-e**3/6
p=F(19,20)*(1-F(1,256)**2)
r=1-e*e/2
s=1-F(1,50)
h=1-F(36,100)**2/2
assert F(141,100)**2<2
bell=p*p*F(141,100)*(r*r+h*s*r-e*e/2)-F(4,1000)
assert bell>F(23,10)
dc=(F(1,20)+F(1,1000)+F(1,256)**2+F(1,5)*(1-r))/F(19,20)
assert 2*dc/F(24,25)<F(12,100)
assert F(24,25)**2<1-F(1,4)**2
fail=4*tail(125)+16*tail(F(25,2))+3*tail(F(125,8))
assert fail<F(1,10000)
print('CHSH >',bell,'angle error < 3/25, failure < 1/10000')
