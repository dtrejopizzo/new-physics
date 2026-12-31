from fractions import Fraction as F
pi=F(22,7)
lo=F('3.14159')
z=F('.004')
v=z*z/2
gap=375
J=(16/(9*pi*pi))**2*z*z
T=pi/(4*J)
Tmin=lo/(4*((16/(9*lo*lo))**2*z*z))
hold=2*v/(gap-2*v)+T*(F(3,8)*z**4+v*v/(gap-2*v))
eps=hold+v*(pi/750+12)+F('.000702')**2
bias=2*eps/(1-eps)
m=50000*F('.09')*(1-eps)
risk=2*(1/m+3/m**2+F('1e-10')+bias*bias)
floor=4/(2*100000*F('.11')**2/(1-F('.08'))+2*pi*pi/F('.04'))
for x in (Tmin,T,hold,eps,bias,risk,floor):
    print(x*10**12//1,x*10**12//1+1)
assert 1500000<Tmin<T<1520000
assert eps<F('.00025') and risk<F('.000447') and floor>F('.00128') and m>4400
