from fractions import Fraction as F
from math import isqrt
assert F(5,6)**2>2*F(13,24)**2
assert 3*26+27*4+66*F(5,2)==351
assert 36*F(16,3)+120*F(35,8)==717
base=sum((F(2*n+1,2)-F(isqrt(n*(n+1)*10**24),10**12))/2**(n+1) for n in range(12))
base+=F(104,4096)+4*F(1,1000)**2*(4*13+52*3)+F(56,10000)
for T in (400,500,600):
    delta=12*(F(351,T**2)+F(717,T**3))
    risk=base+(10*delta+10*15*12*F(1,100000))**2
    print(T,'risk upper x1e6',-int(-risk*10**6//1))
assert risk<F(336040,10**6)<F(3,8) and 300000==500*T
