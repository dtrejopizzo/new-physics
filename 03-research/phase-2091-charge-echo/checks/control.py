from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
g=F(615,1000);h=F(96,100)*g;k=h*g
a,b,c=12000,18000,11000
assert 2*a+3*b+2*c==100000
def rem(n,l):return up(F(3*n+4,n**3))/l**2
err=up(4/(a*g**2)+1/(a*h**2)+3/(b*k**2))/2+2*rem(a,g)+rem(a,h)+3*rem(b,k)
y=[1,-6,6]
def moment(k):
    return sum(F(a,i+k+1) for i,a in enumerate(y))
assert moment(0)==moment(1)==0 and moment(2)/2==F(1,60)
assert sum(a*moment(i) for i,a in enumerate(y))==F(1,5)
L=105
assert 6*L==630
bias=F(6615,60*L**2)
assert bias==F(1,100)
base=up((F(4,c)+err**2)/g**2)
total=base+2*bias/g
assert total<F(89,1000)
print("RMS ceilings in millionths",int(base*10**6)+1,int(total*10**6)+1)
