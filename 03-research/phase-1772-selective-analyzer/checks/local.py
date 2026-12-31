from fractions import Fraction as F
from math import isqrt
def root_up(x):
    v=F(isqrt(int(x*10**24))+1,10**12)
    assert v*v>=x
    return v
gates=max(sum(1 if n==0 else 3 for n in range(j,12,3)) for j in range(3))
assert gates==12
theta=F(11,7)
assert 12*theta+15*3*theta**2/2<75
base=sum((F(2*n+1,2)-F(isqrt(n*(n+1)*10**24),10**12))/2**(n+1) for n in range(12))
base+=sum(F(2*n+1,2**(n+1)) for n in range(12,15))+F(4*16+52,2**15)
print('ideal upper x1e6',-int(-base*10**6//1))
for time in [100000,300000,600000,1000000]:
    delta=gates*F(75,time)
    pre=base+4*F(1,1000)**2*(4*13+52*3)
    rms=root_up(pre)+10*15*F(1,100000)*root_up(11)+10*delta
    risk=rms*rms+56*F(1,10000)
    print(time,'risk upper x1e6',-int(-risk*10**6//1))
    if time>=300000:assert risk<F(3,8)
