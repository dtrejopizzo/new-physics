from fractions import Fraction as F
from math import factorial
t=F(1,100)
L=F(4,5)
R=F(35,100)
E=1/sum((100*F(1,20))**j/factorial(j) for j in range(40))
w=288*t**3*E
r=4*(12*t*t*E+2*w)
c=L*(F(88,7)*t*t/F(244,100)+r/2)
assert (1-w)*L*L*(F(7567,100000)-r)>F(4835,100000)
assert F(78120,10**6)+c<F(7856,100000)
assert F(1111,10000)+r<F(112,1000)
assert F(1,10)*(1-F(1,20))>F(7856,100000)
assert F(32,100)**2>F(1,10)
assert 2*F(8,5)<F(9,5)**2
assert 2*sum(F(161,100)**j/factorial(j) for j in range(15))>10
assert F(9,5)**2>F(322,100)
assert F(3,2)**2*2<F(213,100)**2
assert F(213,100)*F(9,5)*F(35,100000)<F(15,10000)
assert F(213,100)*F(9,5)*F(25,10**6)<F(1,10000)
assert 4*3*(1+F(4,10000))**2<F(35,10)**2
assert (40+F(35,10)**3/2)*(1+F(4,10000))<62
for e,N in [(F(15,10000),90000),(F(7,1000),100000)]:
    n=N*44//100
    m=N-n
    d=F(1,10000)
    b=F(4835,100000)*F(996,1000)-F(112,1000)*(F(18,10)*e+e*e)
    V=F(7856,100000)+F(64,100)*(e+d)+(e+d)**2
    tau=(F(64,100)+2*e)*d+d*d
    assert V/m<F(13,10000)**2
    risk=(V*(F(1,n)+(1+R/L+(R/L)**2)/m)+tau*tau+2*tau*R*F(13,10000)/L)/b**2
    print(N,'capture error',e,'risk upper billionths',int(risk*10**9)+1)
    assert risk<F(2044,10**6)
