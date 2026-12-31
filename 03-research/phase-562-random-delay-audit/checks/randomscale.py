from fractions import Fraction as F
from math import factorial
N=2**34
m=N//8
w=F(1,2**23)
g=w/800
assert N*8*g>=20
tail=2*F(4,20)**16*(1+F(20,15))
assert tail<F(1,10**9)
assert 8*(m-1)<N
assert F(1,4096)+w<F(1,4000)
assert F(1,4096)+2*w<F(1,4000)
assert 16*F(6,100)+F(4,1000)<1
collision=F(4,1000)*(1+F(1008,1000)/(8*F(6,100)))
assert collision+F(130,65536)<F(15,1000)
assert 8*16+F(1008,1000)<130
err=F(4,10**7)
assert (1-tail-F(15,1000))*F(204,10**6)-err>F(8,40000)
assert tail+err<F(5,10**7)
assert F(204,10**6)<F(1429,100000)**2
p=(F(243,1000)+F(1429,100000))**2+F(8,10000)
t=F(3550,50000)
z=50000*(t-p)**2/(2*t)
assert p<t and sum(z**i/factorial(i) for i in range(40))>200
print('dimension',N,'duration upper',101*N)
print('continuous and grid collision ceilings ppm',int(collision*10**6)+1,int((collision+F(130,65536))*10**6)+1)
print('null ceiling ppm',int(p*10**6)+1,'tail exponent floor milliunits',int(z*1000))
