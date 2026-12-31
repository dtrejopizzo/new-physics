from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(90))
n=7200
r=F(165,1000)
q=F(28,100000)
H=3*q
assert F(314,100)-F(181,1000)/r>2
x=24*r*(F(1,6)-F(1,6)**3/6)**2
y=4*H/r
assert x>y
assert x/2-2*H>F(4,1000) and (x/2-2*H-F(4,1000))**2>x*y
for N,t,eff,d,p,k,v in [
    (9300,44200,F(8,10),F(8,10000),F(2,10000),1,F(1,10**6)),
    (8250,50500,F(9,10),F(1,1000),F(22,100000),2,F(3,10**6))]:
    assert t+6*N==100000 and eff*N>n
    assert F(167,10000)**2<q
    assert eff*(F(167,10000)-d)**2>p
    assert d*d<v
    z=t*p/(1-p)
    rank=tail(t*p)*sum(z**j/factorial(j) for j in range(k+1))
    bad=max(rank,tail(n*F(42,1000)**2/2),tail(n*F(73,1000)**2/6))
    miss=6*tail(2*(eff*N-n)**2/N)+6*tail(n*F(36,1000)**2/(2*(F(46,100)+2*F(36,1000)/3)))+64*tail(n*F(96,1000)**2/6)+(t*v)**(k+1)/factorial(k+1)
    print('efficiency',eff,'rank false ppm',int(rank*10**6)+1)
    print('false ppm',int((bad+F(2,1000))*10**6)+1)
    print('miss ppm',int(miss*10**6)+1)
    assert bad+F(2,1000)<F(5,1000) and miss<F(5,1000)
