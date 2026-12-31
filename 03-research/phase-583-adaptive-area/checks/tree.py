from fractions import Fraction as F
from math import comb
m=2**55
N=8*m
def coef(j):
    return sum((-1)**i*comb(16,i)*comb(8*(m-1)+j-i*m+15,15) for i in range(8))
assert 2*N*N*(coef(0)-coef(1))<49*coef(0)
s=sum((k-1)*min(1,F(10,2**k)) for k in range(2,59))
assert s<8 and (58+2*s)/4<F(431,100)**2
B=2**21
eps=58*(F(22,7*2**22)+F(1,10**6))
for h,C in [(F(1,10**7),F(431,100)),(F(9,10**8),F(481,100))]:
    a=F(134,10**6)
    assert F(270,10**6)+eps+59*h/4096<F(372,10**6)
    assert a+C*16*h<F(1,1000)
    assert (a+C*B*h)**2*F(3201,200*1448)<F(12,1000)
    print('radius in billionths',int(10**9*h),'amplitude coefficient',C)
