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
from itertools import product
for bits in product((0,1),repeat=4):
 x,y=bits[:2],bits[2:]
 scores=[]
 for i,j in product((0,1),repeat=2):
  def first(z,l):
   if z[l]:return 1-2*l,1
   return (2*l-1)*z[1-l],2
  A,ca=first(x,i);B,cb=first(y,j)
  scores.append(A*B)
  assert 2<=ca+int(bool(A))*cb<=4
 assert sum(scores)==4*(x[0]-x[1])*(y[0]-y[1])
print('16 strings and 64 ordering controls passed')
for H,budget in [(F('.8'),290000),(F('.52'),267000)]:
 cost=2+H*(3-H)/2+4*h
 margin=F(budget,N)-cost
 assert margin>0
 overflow=em(N*margin**2/2)
 risk=upper+R**2*overflow
 assert risk<lower
 print('cap',budget,'mean ceiling',cost,'tail upper ppb',int(overflow*10**9)+1)
 print('upper ceiling, lower floor times 1e12',int(risk*10**12)+1,int(lower*10**12))
