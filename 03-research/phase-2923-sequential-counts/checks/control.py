from fractions import Fraction as F
from math import factorial
def em(x):
 return 1/sum(x**j/factorial(j) for j in range(100))
N=100000; R=F('.12');a=F('.225');k=F(1,3);alpha=F('.91')
mean=R*16/35
base=F(3,4)+k/4
assert alpha**2<=base
envelope=base+R**2/(8*(1-R*R))+mean/4*(1/(1-R)+k*k/(1-k*R))
assert k/(1-k*R)<1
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
for k,r in product((F(1,10),F(1,3),F(2,3),F(1)),(F(0),F('.12'),F('.4'))):
 beta=(1/k-1)/2
 K=k/(1-k*r)
 A=1/(1-r)
 for i in range(1,101):
  z=F(i,100)
  s=min(z,1-z)
  assert s*s/(z+beta-r*s)<=K*z
  assert s*s/(z-r*s)<=K*z+(A-K)/2
print('terminal bounds grid passed')
# One adaptive attaining tree. First d. On click count the two spin outputs.
# On empty count h then spin +. List mass and transverse derivative.
for eta in (F(1,5),F(1,2),F(4,5),F(1)):
 l=1-eta
 w=eta**2/2
 b=eta*l/2
 tree={'111':(0,0),'110':(w/2,w/2),'101':(w/2,-w/2),'100':(b,0),
       '011':(w/2,w/2),'010':(w/2+b,-w/2),'001':(b,0),'000':(b+l*l,0)}
 assert sum(p for p,d in tree.values())==1 and sum(d for p,d in tree.values())==0
 trace=sum(d*d/p for p,d in tree.values() if p)
 assert trace==w*(3+eta/(2-eta))/2
 print('transmission and eight-leaf optimum',eta,trace)
