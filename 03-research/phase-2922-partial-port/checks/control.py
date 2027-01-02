from fractions import Fraction as F
from math import factorial
def em(x):
 return 1/sum(x**j/factorial(j) for j in range(100))
N=100000; R=F('.12');a=F('.225');k=F(1,3);alpha=F('.91')
mean=R*16/35
base=F(3,4)+k/4
assert alpha**2<=base
envelope=base+(1-k*k)*mean/4+(base+(1-k*k)*R/4)*R**2/(4*(1-R*R))
lower=(2+alpha*mean)**2/(N*a*envelope+24/R**2+alpha**2+F(32,5)*alpha/R)
h=F('.0002')
g=a/(a+4*h+4*h*h)
assert g>F('.996')
n=100;m=1250;L=2*n+m
c=F('.39')*n
assert g*g*(1-F('.8')**2/6)**2/2>F('.39')
phase=1/F(m)+2*12/(36*c**3)+4*(1-g)**2/c+8*em(c*F('.8')**2)
mu=a*N
D=mu-L-1
inv=1/D+mu/D**2/(mu/2-L-1)
s=F('.99')
upper=4*s*s*inv+R**2*((1-s*g)**2+s*phase)+4*R**2*(em(mu/8)+2*N*F(4,2**40))
print('risk lower floor and upper ceiling in 1e-12',int(lower*10**12),int(upper*10**12)+1)
print('phase chord upper in 1e-9',int(phase*10**9)+1)
assert lower>upper

from itertools import product
for z,m,r in product([F(i,8) for i in range(-8,9)], [F(i,8) for i in range(-8,9)],[F(i,8) for i in range(9)]):
 if abs(m)>1-r:continue
 for K in [F(0),F(1,3),F(1)]:
  b=(1-z*z)*(1+K-(1-K)*r+(1-K*K)*z*m)/2+1-(m+r*z)**2
  assert b<=1+(1+K)/2
print('endpoint inequality rational stress grid passed')
