from fractions import Fraction as F
pi=F(22,7)
assert F(1,4)+4*F(3,16)==1
j=pi*F(1733,4000)
assert 1733**2>3*1000**2
a=F(3,4096)
b=F(3,128)
assert (512*pi+j)*a+pi*(a+b)<F('1.3')
T=257*2+4
l=F((T+2)*70,700000)
r=l+F(T*78,700000)
e=8*l*r*(4*(512*pi+j)*F(3,2048**2)+4*pi*(F(3,2048**2)+F(6,64**2)))
total=e+8*T*6*F(1,10**7)+64*F(5,10**6)
assert total<F('.0064')
assert 528+4096==4624 and T==518
print('clock',T,'score upper in millionths',-(-total*10**6//1))
