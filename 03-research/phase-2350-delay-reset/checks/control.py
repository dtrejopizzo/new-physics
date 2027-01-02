from fractions import Fraction as F
from math import factorial
assert sum(F(20**i,factorial(i)) for i in range(41))>10**8
rms=F(6001,1000)
assert 6/F(9999,10000)<rms
err=F(42,100000)+(40*rms/10**6+F(1,1000)*2*rms/1000)/F(999999,10**6)+F(9,10**6)+F(2,10**8)
assert err<F(69,100000)
assert (F(6,10)+F(48,10000)+err)**2+(F(4,100)+err)**2<F(61,100)**2
assert F(11,10)*err+F(1,10**28)<F(76,100000)
assert 2*rms/1000+F(36,10**6)+F(2,10**8)<F(121,10000)
floor=F(4,100)**2*(1-100000*F(8,100)**2*F(121,10000)**2/8)
assert floor>F(158,100000)
print("overlap error upper",err,"hidden lower",floor)
