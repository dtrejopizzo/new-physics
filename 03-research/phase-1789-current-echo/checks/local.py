from fractions import Fraction as F
from math import factorial
def lower_exp(x):
    return sum(x**j/factorial(j) for j in range(80))
P=[1]+[0]*30
for j in range(1,31):
    for n in range(j,31):
        P[n]+=P[n-j]
d=sum(P)
assert d<2**16 and F(27,1000*31)<F(9,10000)
assert d*d/lower_exp(F(225,8))<F(3,50)**2
# Temporal Fourier coefficient bounded by half of the phase detuning.
alpha=F(22,7)*F(1,1000)/4
assert F(8,1000)+3*alpha<F(104,10000)
assert lower_exp(F(314,100)**2)>18000
print('retained dimension',d,'orbit upper',F(8,1000)+3*alpha)
print('false-pass probability lower for resonant vacuum test',1-F(100000,36000*251))
