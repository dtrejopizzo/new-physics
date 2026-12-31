from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**16//x.denominator)+1,10**8)
a,b,s,m,L,r=F(19,20),F(9,10),F(24,25),F(1,10),F(19,20),F(4,45)
u=a*m
w1,w0=u,(1-u)/4
w=1-w1-w0
assert m*(1-2*b*m)/(1-r)+m*m*(1-2*b)/r==0
V=b*m*(1-b*m)/(1-r)+m*m*b*(1-b)/r
v0,v1=V/w0,V/w1
R=((1-u)/(1-m))**2/L*(F(19,18)*up(v0+v1)+F(1,18)*(up(v0)+up(v1)))**2
T=1/(L*w*s*7/(8-s))
print('scaled risk ceilings (millionths)',*[int(v*10**6)+1 for v in [T,R,T+R]])
assert T+R<4
