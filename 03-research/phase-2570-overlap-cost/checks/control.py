from fractions import Fraction as F
from math import factorial
def upper(x):
    return 1/sum(x**j/factorial(j) for j in range(50))
N=50000
a=2*N*F(1,100)**2
b=24000*F(3,100)**2/2
risk=2*(upper(a)+upper(b))
assert risk<F(132,10**6)
p=F(1,2)
assert F(84,100)**2/F(52,100)>F(135,100)
for t,k,r in [(30,90,162),(45,60,72)]:
    assert F(t,100)<p and F(k*t,10000)==F(27,100)
    assert F(k,100)**2/p==F(r,100)
    for cos in (-1,0,1):
        assert sum((p-s*F(t*k,10000)*cos)/4 for s in (-1,1,-1,1))==p
print('risk upper ppm',int(10**6*risk)+1,'matched ratios 1.62 and 0.72')
