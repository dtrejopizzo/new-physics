from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
H=100
loss=2*(H+1)*F(1,100)**2
assert loss==F(202,10000)
g=F(615373,10**6)-loss
assert g>F(595,1000)
g=F(595,1000)
h=F(96,100)*g;k=h*g
a,b,c=12000,18000,11000
assert 2*a+3*b+2*c==100000
def rem(n,l):return up(F(3*n+4,n**3))/l**2
err=up(4/(a*g**2)+1/(a*h**2)+3/(b*k**2))/2+2*rem(a,g)+rem(a,h)+3*rem(b,k)
risk=up((F(4,c)+err**2)/g**2)
assert risk<F(61,1000)
print("floor and RMS upper in millionths",int(g*10**6),int(risk*10**6)+1)
print("path uses, bank and output supplies",6*b+2*c,(6*b+2*c)*25857)
for n in (1,4,16,64,256):
    z=F(1,n)
    lo=(1-z/2)**n
    hi=(1-z/2+z*z/24)**n
    assert F(1,2)<=lo<=hi<F(61,100)
    print(n,int(lo*10**6),int(hi*10**6)+1)
