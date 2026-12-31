from fractions import Fraction as F
def exp(x):
    a=s=F(1)
    for j in range(1,21):
        a*=x/j
        s+=a
    return s,s+a*x/21/(1-x/22)
l,h=exp(F(1))
assert (1-100000/l**20)*(1+1/h**2-2*F(13,24)/l)/4>F(18,100)
b=exp(F(11,10))[1]
err=b*(1/F(316)+F(4,10000))
assert (b*F(335,10000)+F(142,100)*h*err)**2<F(21,1000)
assert F(335,10000)**2>F(112,100000)
t=F(8,100)/(h*b)
power=50000*t*t/(2*(F(112,625)+2*t/3))
assert power>12
pi=F(22,7)
angle=(pi/2)**2*(h*b)**2*F(112,100000)+pi**2/l**12
assert angle<F(43,100)**2
assert (F(43,100)+err)**2<F(195,1000)
assert (1-100000/l**20)/4>F(249,1000)
print('Disk: static > .18, switched < .021. Annular angle: static > .249, switched < .195 rad^2.')
