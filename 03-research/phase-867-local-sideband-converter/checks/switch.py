from fractions import Fraction as F
from math import comb
T=40000
D=6144
pi=F(22,7)
assert 2*4**10<16*comb(20,10)
assert 20*pi*F(3,2)/32<3
assert 4*F(5,4)*F(11,4)**3<120
assert (F(3,2)-F(1,32))**2>2
assert 1-F(2,32)>F(1,2)
tail2=F((120*640**10)**2,19*(T-1)**19)
assert pi**2*tail2<F(1,10**12)**2
risk=4*100000*F(1,10**12)
assert F('3.932207')+risk<F('3.94')<F('3.958229')-risk
v=3*pi/8
assert v<F('1.18') and v*(D-1+F(3,2))<7250
print('T',T,'duration',2*T+2,'state norm error < 1e-12')
print('scaled risk perturbation <',risk)
