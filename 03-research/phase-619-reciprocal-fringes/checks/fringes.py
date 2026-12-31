from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(36))
p=F(19,20)*(1-F(1,256)**2)
tv=F(1,2000)
assert p*p/2-tv>F(9,20)
e=F(1,20)
err=3*e
assert 2*(p*p*F(3,4)-4*tv)>1+2*err
d=F(11,100)
assert F(1,10)+8*tv/F(9,20)<d-d**3/6
failure=2*tail(F(2000))+8*tail(40000*e**2/8)+4*tail(F(200))+16*tail(20000*F(7,100)**2/8)
assert failure<F(1,5000)
print('test threshold',1+err,'power margin',2*(p*p*F(3,4)-4*tv)-1-2*err)
print('simultaneous failure < 1/5000, angle < 11/50')
