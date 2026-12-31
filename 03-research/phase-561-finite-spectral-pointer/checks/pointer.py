from fractions import Fraction as F
from math import factorial
pi=F(22,7)
T=600000000000
w=F(1,2**23)
gap=w/800
tail=(8*pi/(T*gap))**16
assert tail<F(2,10**9)
err=tail+F(4,10**7)
assert err<F(5,10**7)
assert (1-tail)*F(201,10**6)-F(4,10**7)>F(8,40000)
assert F(201,10**6)<F(1418,100000)**2
p=(F(243,1000)+F(1418,100000))**2+F(8,10000)
t=F(3550,50000)
z=50000*(t-p)**2/(2*t)
assert p<t and sum(z**i/factorial(i) for i in range(40))>250
bins=1+int(T*w*F(10025,10000)/6)
print('tail rounded up ppb',1+int(tail*10**9))
print('maximum accepted Fourier modes',bins*65536)
print('null ceiling ppm',1+int(p*10**6))
print('direct tail exponent floor milliunits',int(z*1000))
print('first label only maximum accepted modes',bins*256)
assert bins*256<3100000
