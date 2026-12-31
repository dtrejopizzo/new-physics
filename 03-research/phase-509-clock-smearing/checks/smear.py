from fractions import Fraction as F
from math import isqrt
def upper_sqrt(v):
    return F(isqrt(v.numerator*10**14//v.denominator)+1,10**7)
N=P=4
H=2*(N+P)
a,b,c=16000,11000,2000
assert (N-1)*a+N*(b+c)==100000
eta=F(4,5)
p=F(2*(N+2*P),5*H)
v=1/(4*c*p*p)
C=F(8,3)
h=F(1,20)
G=5*(N+P)*(1+8*h/H)
W=C*(F(4*(2*N-1),b)/eta+4*G/(a*eta)+32*G*(N-1)/(a*b*eta**2*h))
variance=W*(1+4*upper_sqrt(v)/eta**5)+4*v/eta**6
base=F(1,20)+F(1,800)+F(N,9*P**2)+h/10+4*h*h+upper_sqrt(variance)
for shift,rms in [(0,0),(0,50),(10,50),(10,75)]:
    x,y=F(shift,1000),F(rms,1000)
    pi=F(22,7)
    risk=base+pi*x+(pi*y)**2+(x+y)/10
    print(shift,rms,int(risk*10**6)+1)
    assert risk<F(1,2)
