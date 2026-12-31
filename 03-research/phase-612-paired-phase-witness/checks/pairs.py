from fractions import Fraction as F
from math import factorial
a=F(19,20)**3
b=F(36,1024)+F(9,2000)/a
p=F(99,100)**2
d=F(1,100)
e=F(13,200)
t=e*F(49,50)
assert 1-F(22,7)**2/512>F(49,50)
x=50000*t*t/(2*(8+2*t))
assert 16*10000 < sum(x**j/factorial(j) for j in range(40))
bias=2*b+b*b+d
R=p*a*a
assert (F(1,2)+F(9,2000))**2 < F(1,2)
assert R*(1-bias)>F(1,2)+2*e
angle=F(19,100)
assert bias+e/R < angle-angle**3/6
print('reference radius',R,'relative bias',bias,'noise',e)
print('joint rejection margin',R*(1-bias)-F(1,2)-2*e)
print('tail exponent',x,'angle',angle)
