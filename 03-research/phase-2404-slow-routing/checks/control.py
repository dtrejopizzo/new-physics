from fractions import Fraction as F
pi=F(22,7)
T=3*(257*2+2)+6
assert T==1554
assert [1564+2*w for w in (4096,1024)]==[9756,3612]
l=F(1556*70,700000)
r=l+F(T*78,700000)
v=F('1.004')*(F(3,2048)+F(1,512)+F(1,511))
assert v<F('.0054') and l<F('.156') and r<F('.329')
assert 3*513*pi*F(3,8192)+2*pi*F('1.10')*v<2
z=(F(1,512)+F(1,511))*(F(1,2)+F(100,1022))
b=z/(1-z)
route=8*3*12*513*pi*l*r/4096**2
pair=32*pi*pi*F('.31')*(b+2*v*l)**2
total=route+pair+64*F('.000005')
assert total<F('.0035')<F('.0064')
assert 2*pi*F('1.11')*l/488<F('.0023')
print('clock',T,'score upper scaled by 1e9 rounded upward',-(-total*10**9//1))
