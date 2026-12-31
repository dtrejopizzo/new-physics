from fractions import Fraction as F
eta=F(9801,10000)
gamma=F(98505,100000)
def weights(t):
 return (1-t)**2/8,(1-t*t)/8,(1+t)**2/8
P,A,B=weights(F(89,100))
p,g,h=weights(F(91,100))
C=(B+3*g)/4
flag=p+(1-eta)*C
mass=(h*(3+2*eta)+A*(1+6*eta))/8
D2=3*(B-A)**2/16
H=(P+2*A+h+2*(1-eta)*(5*A+3*h)/8)/2
gain=gamma**2*D2/(4*H)
assert gain>F(3,100)
assert flag>F(3,1000)
assert mass<F(32,100)
def down(x):return x*10**12//1
print('flag lower, mass upper, gain lower',down(flag),-down(-mass),down(gain))
Qmax=P+(h+3*A)/4
gain=gamma**2*D2/(4*H-gamma**2*D2/Qmax)
assert F(1733,1000)**2>3
lip=5*gamma*F(1733,1000)*(h+A)/4
cut=F(9999,10000)*gain/lip
delta=min(2*(gain-lip*cut),flag*cut**2/2)
print('refined gain, upper Lipschitz, cut, trace deficit',down(gain),-down(-lip),down(cut),down(delta))
assert delta>F(2747,10**9)
