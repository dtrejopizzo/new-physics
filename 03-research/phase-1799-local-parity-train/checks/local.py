from fractions import Fraction as F
from math import factorial
N=100000
def exp_lower(z):
    return sum(z**j/factorial(j) for j in range(90))
# 1798 interval endpoints, each rounded down.
v=F(218162,10**6)*F(19,20)**2
n=N//2
risk=4*(2/(n*(3*v/4)**2)+4/exp_lower(n*v*v/128))
reset=4*N/exp_lower(F(30))
def up(z):
    return -(-z*10**9//1)
assert F(3072,499)<F(5,2)**2 and F(12582912,499)<159**2
assert 19*F(5,2)**2<11**2 and 11*159*F(2,5)+F(11**3,2)<1400
print('visibility lower ppb',int(v*10**9),'product risk upper ppb',up(risk),'reset TV upper ppb',up(reset))
for gap,decay in [(1200,2/exp_lower(F(3*1200,400))),(2000000,F(1))]:
    entry=decay/(6*gap)
    square=40**2*16*N*entry**2
    assert square<F(1,4)
    tv=square/(2*(1-square))+reset
    joint=risk+4*tv
    separate=F(1682,1000)-4*tv
    print('gap',gap,'TV upper ppb',up(tv),'joint upper ppb',up(joint),'separate lower ppb',int(separate*10**9))
    assert joint<F(1,100) and separate>1
