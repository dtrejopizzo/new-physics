from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
c,a,S=F(2,5),F(4,5),114
pi=F(22,7)
K=pi*F(5,2)
def risk(bias,rms,guard=None):
    eps=24*(pi**2/32)**9+K/27000+F(1,10**8)+K*bias+K*K*rms*rms
    if guard is not None:
        eps+=F(3,4)*(rms if guard==0 else min(rms,rms*rms/(4*guard)))
    gain=(2*eps+up((c+2*eps)/100000))/c/a
    t=F(8,21)
    lam=(3+t+up((3+t)**2-8))/2
    scale=up(lam*45/29)
    err=scale*up(S*(c+2*eps)/(a*2222)+(2*eps*up(F(S))+up(F(2))*pi/4096)**2)+gain+up(t*F(2,10**8))/a
    return ((1+(2*eps/c+F(16,1000))/a)*err+F(25,10000))**2+2/F(27,10)**8
for j in (0,1000,1500,2000,2500,3000,4000):
    print(j,'ppm centered upper millionths',-(-risk(0,F(j,10**6))*10**6//1))
for b,j,g in [(0,1800,F(1,25)),(0,1750,F(1,25)),(0,1500,F(1,25)),(10,1000,F(1,25)),(0,250,0),(0,300,0)]:
    bound=risk(F(b,10**6),F(j,10**6),g)
    print('bias and rms ppm',b,j,'guard',g,'risk upper millionths',-(-bound*10**6//1))
    if j in (1750,1500,1000,250): assert bound<F(1,8)
