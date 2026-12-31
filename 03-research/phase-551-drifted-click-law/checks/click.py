from fractions import Fraction as F
pi=F(22,7)
L=2*pi*749999*15
assert L*F(4,10**7)*F(1001,1000)<29
r=pi*2**23+pi*256*4096+F(3,2)+29
e=2*(r/(19*10**8))**2+F(150,10**6)
print("timing with legacy bank",e)
assert e<F(638,10**6)
assert F(32*32,1)/F(31999,1000)**3<F(32,1000)
assert F(65535,2**20)+F(1,2**23)<F(63,1000)
a=F(15,10**12)
cost=4*L*a*F(32,1000)*F(63,1000)**2/8
assert cost*10**9+2911<3000
print('extra ppb',10**9*cost)
larger=cost*2000
assert larger<F(150,10**6)
assert L*a*2000*F(1001,1000)<3
print('reallocated ppb',10**9*larger)
