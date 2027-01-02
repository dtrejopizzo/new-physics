from fractions import Fraction as F
a,c,d,N=F(4,5),F(19,20),128,25000
q=F(1,2*d)
b=F(347,1000)
assert ((1-a)/a)**2<1+a*a-2*a*c<b*b
assert (1+a)**2>a*a*(1+a*a+2*a*c)
nu=(a*b-(1-a))/(16*d*d)
assert 2*N*nu<1
M=1/(1-2*N*nu)
J=N*M*(q*(1-q)/2+q*q+2*nu)
R=F(1,100)
assert (1-25*R/2)**2>J*(R+(M-1)/25)
s=F(98,100)**2
w=F(3,1000)
assert (F(d*d-1,12)+F(1,4))*w*w<F(25,1000)
n=N//4
r=a*s*F(975,1000)/2
z=n*r*r/32
from math import factorial
u=2*s/(n*F(3,4)**2*r*r)+8/sum(z**j/factorial(j) for j in range(50))
u+=8*N*(F(22,7)/(200000-w))**2
print('absolute mass upper ppm',int(10**6*M)+1,'J upper',int(J)+1,'joint risk upper ppm',int(u*10**6)+1)
assert u<F(44,10000)
