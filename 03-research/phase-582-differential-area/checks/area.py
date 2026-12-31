from fractions import Fraction as F
from math import comb
m=2**55
B=2**21
def peak(n):
    return sum((-1)**i*comb(n,i)*comb(n*(m-1)//2-i*m+n-1,n-1) for i in range(n//2))
R=F(8*m*peak(8)**2,peak(16))
assert R<F(538,100)
assert R*58/4<9**2
h=F(5,10**8)
eps=58*(F(22,7*2**22)+F(1,10**6))
assert eps+F(32,10**6)<F(134,10**6)
assert F(270,10**6)+eps+58*h/4096<F(372,10**6)
assert 1448**2<B
assert (F(134,10**6)+9*B*h)**2*F(3201,200*1448)<F(12,1000)
assert F(134,10**6)+9*16*h<F(1,1000)
assert 8192**2<64*(16+B//2-1)<64*(16+B//2+1)<8193**2
assert F(128*8192,(32+8193)**2)*(1-F(1,10**8))-F(1,10**8)>F(15,1000)
assert F(44,7*B)<F(3,10**6)
print('peak ratio millionths floor',int(10**6*R))
print('uniform residual gain over SCB1',int(h/F(5,10**10)))
