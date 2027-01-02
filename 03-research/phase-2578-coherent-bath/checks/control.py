from fractions import Fraction as F
from math import factorial
n,T,d=25000,50000,128
a,c,s=F(4,5),F(85,100),F(98,100)**2
assert F(4,5)>c*c
w=F(3,1000)
b=1-(d*w)**2/2
r=s*a*c*b/2
z=n*r*r/200
u=4*s/(n*F(4,5)**2*r*r)+8/sum(z**i/factorial(i) for i in range(50))
u+=8*T*(F(22,7)/(200000-w))**2
f=1-F(99,100)**2
C=(1-f)*a*a/(d*(1-a*a))+f*a*a/2
l=1/(1+T*C/4)
print('contrast lower ppm',int(r*10**6),'upper ppm',int(u*10**6)+1,'local lower ppm',int(l*10**6),'ratio ppm upper',int(u/l*10**6)+1)
assert u<F(29,10000) and l>F(39,10000)
