from fractions import Fraction as F
from math import factorial
N=100000
p=F(76,100)
l=F(1,200)
t=F(76,10000)
g=F(32,3000)
R=F(236,100)
assert p+48*l==1 and R**2>F(89,16)
assert R/2+F(1057,3000)<F(8,5)
# exp(x) <= 1/(1-x)
D=t*R/(1-t*F(8,5))
assert p*D/3<l
a=t*g-t*t*F(89,16)/8
# exp(-a) <= 1/(1+a)
rate=p*a/(1+a)
def tail(b):
 return 1/sum((N*b)**i/factorial(i) for i in range(19))
assert tail(rate)<F(46,1000)
delta=F(1,150000)
assert tail(rate-p*D*delta/3)+N*l*delta<F(1,20)
print('Signal probability',p,'pilot probability per word-setting',l)
print('Null < 0.046, miss < 0.05 at summed error <=',delta)
