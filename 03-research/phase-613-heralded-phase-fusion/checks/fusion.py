from fractions import Fraction as F
from math import factorial
eta=F(19,20)
g=4096
eps=F(1,8192)
assert 2*F(9,16)*(1/F(3*g**3)+1/F(6*g**2))<eps**2
a=eta**6/2
h=eta**3/2+(2*eta*(1-eta))**3/4
lo=h-24*eps
hi=h+24*eps
p=lo*F(99,100)**2
e=F(13,250)
t=e*F(49,50)
x=19000*t*t/(2*(2+F(4,3)*t))
y=2*50000*(p-F(19,50))**2
def exp_lower(z):
    return sum(z**i/factorial(i) for i in range(40))
assert exp_lower(x)>16*2000 and exp_lower(y)>2000
radius=a/hi
err=(a/100+72*eps)/lo+F(9,2000)+e
assert radius-err>F(17,24)+e
angle=F(11,100)
assert err/radius<angle-angle**3/6
print('ideal herald',h,'attempt floor',p,'radius floor',radius)
print('rejection margin',radius-err-F(17,24)-e,'angle',angle)
print('score exponent',x,'quota exponent',y)
