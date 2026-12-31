from fractions import Fraction as F
from math import factorial
pi=F(22,7)
N=100000
d=256
w=F(1,2**23)
delta=F(1,4096)
R=(d-1)*delta/(2*d)+w/2
assert R<delta/2
k=F(32063,1000)
assert (k-32)/(k+32)<F(1,1000)
assert F(32,1)/k>F(998,1000)**2
# rms phase averaged over the period and centered spectral weights
var=delta**2/F(12)+w**2/F(4)
ideal=1-var*pi**2/(3*delta**2)
err=F(5,1000)
p=d*w/delta*8/pi**2*(ideal-2*err)
print('witness lower ppm',int(p*10**6))
assert p>F(72,1000)
u=F(120,2048)+F(1,1000)
v=p-F(1,1000)
for margin in (F(66,1000)-u,v-F(66,1000)):
    assert margin>0
    z=2*N*margin**2
    print('tail exponent floor',int(z))
    assert sum(z**i/factorial(i) for i in range(25))>200
