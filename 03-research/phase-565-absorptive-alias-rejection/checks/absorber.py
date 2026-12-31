from fractions import Fraction as F
from math import factorial
B=2**21
N=2**58
pi=F(22,7)
g=F(1,800*2**23)
assert N*g/B>19
tail=2*F(4,19)**16*(1+F(19,15))
assert tail<F(3,10**9)
assert 1448**2<B and F(16,1448)<F(12,1000)
assert F(1,4096*64)**2<F(2,10**11)
T=10**16
L=2*pi*N/B
rms=L+pi*2**23+4
assert rms<9*10**11
loss=tail+F(2,10**11)+(rms/T)**2
assert loss+F(4,10**7)<F(5,10**7)
assert (1-F(12,1000)-tail)*F(204,10**6)-F(4,10**7)>F(8,40000)
p=F(66999,10**6)
t=F(71,1000)
z=50000*(t-p)**2/(2*t)
assert sum(z**i/factorial(i) for i in range(40))>200
print('pointer dimension',N)
print('delay ceiling',1+int(L))
print('intrinsic clean loss upper ppb',1+int(loss*10**9))
print('maximum accepted mode count',256*(1+int(F(10025,10000)*N/(B*2**23))))
