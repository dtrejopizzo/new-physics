from fractions import Fraction as F
from math import factorial
def tail(t):
    e=4000*t*t/(2*(F(928,100)+3*t))
    return 1/sum(e**i/factorial(i) for i in range(80))
r=F(88,100)
pre=F(928,100)/(4000*2*F(65,100)**2)+2*tail(F(23,100))
assert pre < F(28,10000)
assert 2*pre+F(5,100)**2 < F(82,10000)
# angular cutoffs .21 + .05 and .32 + .05
def cone(x):
    return 2*tail(r*(x-x**3/6))
a,b=F(21,100), F(32,100)
assert (a+F(5,100))**2/2<F(35,1000)
assert (b+F(5,100))**2/2<F(70,1000)
clip=F(35,1000)**2*cone(a)+4*cone(b)
N=46000
m=6500
l=N-m
d=F(49,1000)
var=2*d*N/(N-1)*(F(1,m)+F(1,l))
risk=(F(24,l)+12*d/m+var+2*clip+2*var*F(m,N)**2)/F(925,1000)**2
print('risk millionths rounded up',-(-risk.numerator*10**6//risk.denominator))
assert risk<F(87,100000)
