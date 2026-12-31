from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
g=F(615,1000);h=F(96,100)*g;k=h*g
a,b,c=12000,18000,11000
assert 2*a+3*b+2*c==100000
def rem(n,l):return up(F(3*n+4,n**3))/l**2
err=up(4/(a*g**2)+1/(a*h**2)+3/(b*k**2))/2+2*rem(a,g)+rem(a,h)+3*rem(b,k)
v=F(9,10);H=105
for n in [64,256,512,1024]:
    W=(1+(4/v**2-1)/n)**H
    risk=(4*W/c+err**2)/g**2
    print(n,2*c*H*n,int(W*1000)+1,int(up(risk)*10**6)+1)
# -log likelihood curvature <= 2v/(1-v)^2 for all angles.
for j in range(-100,101):
    x=F(j,100)
    assert v*(x+v)/(1+v*x)**2<=2*v/(1-v)**2
