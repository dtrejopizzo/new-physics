from fractions import Fraction as F
from math import factorial
T,n,d=50000,12500,64
a,s,rho=F(4,5),F(98,100)**2,F(15,1000)
C=a*a/(d*(1-a*a))
f=1-(1-rho)**2
cm=C*(1-f)+f*a*a/2
l=1/(1+T*cm/4)
r=F(4,10)*F(965,1000)*s
z=n*r*r*(1-rho)**2/50
u=2*s*(1+rho)/((1-rho)*n*F(4,5)**2*r*r)+8/sum(z**i/factorial(i) for i in range(60))
u+=8*T*(F(22,7)/(200000-F(1,100)))**2
print('upper ppm',int(u*10**6)+1,'local lower ppm',int(l*10**6),'ratio upper ppm',int(u/l*10**6)+1)
assert C<a*a/2 and u<F(191,100000) and l>F(218,100000) and u/l<F(875,1000)
assert (1-F(1,2**19))*(T-20)*a*a/16>T*C/4
