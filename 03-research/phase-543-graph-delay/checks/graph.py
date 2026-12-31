from fractions import Fraction as F
from math import factorial
from math import ceil
pi=F(22,7)
B=6*(4*256**2-1)
s0=1024
step=F(3,16)
N=16
poly=sum(F(factorial(N+j),2**j*factorial(j)*factorial(N-j))*8**(N-j)*F(1,16)**j for j in range(N+1))
tail=2*poly*(F(1,512)**N+F(1,step*(N-1)*512**(N-1)))
assert tail<F(1,10**24)
bank=s0+B*32*pi
common=4*s0+2*B*32*pi
sort=2*10**9+pi*255*4096
assert 2*10**9-pi*255*4096>s0
def deg(x):return ceil(2*x/step)
assert 1255**2>=B+1
err=2*tail*(4*1255+2+16)
print('tail upper 1e-28 units',ceil(tail*10**28))
print('per rail error upper 1e-18 units',ceil(err*10**18))
print('bank half, common, sorter degree bounds',*[deg(t) for t in (bank,common,sort)])
print('signal longest stages',4*deg(bank)+deg(sort))
assert err<F(1,10**18)
