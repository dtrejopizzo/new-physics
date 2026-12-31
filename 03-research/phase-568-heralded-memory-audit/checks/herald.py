from fractions import Fraction as F
from math import factorial
def exp_lo(x):
    return sum(x**j/factorial(j) for j in range(45))
e=F(32,100000)
q=F(3,5)*F(988,1000)*e-F(3,10**7)
n=40000
audit=(1+n*q/(1-q))/exp_lo(n*q)
print('audit ceiling ppm',int(audit*10**6)+1)
assert audit<F(5,1000)
assert F(179,10000)**2>e
p=(F(243,1000)+F(179,10000))**2+F(8,10000)
t=F(3650,50000)
v=F(77328,10**6)
for a in (p,v):
    z=50000*(t-a)**2/(2*max(a,t))
    print('tail ceiling ppm',int(10**6/exp_lo(z))+1)
    assert 1/exp_lo(z)<F(4,1000)
assert p<t<v
assert 1-F(1,2)+F(1,8)-F(1,48)>F(3,5)
# Rectangular packet: two tails and multiplier error
assert 4/(3*F(1,100)*3*4096)+2*F(23,1000)<F(1,10)
assert F(1,10)*F(9,10)>t
assert 1/exp_lo(50000*(F(9,100)-t)**2/(2*F(9,100)))<F(1,10000)
assert (40000*F(5,10**7))**2/2<F(3,10000)
