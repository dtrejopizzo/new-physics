from fractions import Fraction as F
from math import factorial as fac
eta=F(4,5)
T=F(1,10**10)
h=F('6.62607015e-34')
k=F('1.380649e-23')
for n in (200,100,80,75):
    t=F(1,n)
    E=1/sum((n*F(1,20))**j/fac(j) for j in range(40))
    w=32*t**3*E
    s=4*t*t*E+2*w
    r=4*s
    assert w<F(1,2) and r<F(377,2000)
    angle=F(3,2)*r/(F(377,1000)-r)
    bath=F(4*22,7)*t*t/F(244,100)
    cost=eta*(bath+2*s)
    lower=F(667412,10**6)-cost
    upper=F(664869,10**6)+cost+eta*angle
    assert lower>upper
    def down(x):return int(x*10**6)
    print(n,'microkelvin floor',down(t*h/(k*T)),'success ppm',down(lower),down(upper)+1,'attempt gap ppm',down((1-w)*(lower-upper)),'blocked ppb',int(w*10**9)+1)
