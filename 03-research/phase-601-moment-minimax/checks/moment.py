from fractions import Fraction as F
from math import factorial
p=F(1,30)
n=10
assert (1+p*(n+2)**2)*F(22,14)**2<16
assert p<F(184,1000)**2
assert p*(1-p)>F(179,1000)**2
tv=4*100000*F(184,1000)/factorial(n)
assert F(179,1000)*(1-tv)>F(175,1000)
def choose(x,k):
    v=F(1)
    for j in range(k):
        v*=F(x-j,j+1)
    return v
for d in range(1,8):
    nodes=[(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
    for x in nodes:
        for y in nodes:
            assert choose(x[0],y[0])*choose(x[1],y[1])*choose(x[2],y[2])==int(x==y)
assert F(36*3,432)==F(1,4)
print('unit aperture, rms 4, 100000 copies: minimax trace distance above 0.175')
print('simplex cardinal identities checked through degree 7')
