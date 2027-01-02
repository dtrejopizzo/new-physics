from fractions import Fraction as F
from itertools import product
from math import factorial
def el(x):
 return sum(F(x)**j/factorial(j) for j in range(100))
for r in (F(-1,2),F(0),F(1)):
 for u,v in product((-1,1),repeat=2):
  a=b=c=F(0)
  for i,j in product((-1,1),repeat=2):
   for e in (-1,0,1):
    p=((1-r)/3+r*(e==0))/4
    d=(e+i*u-j*v+1)%3-1
    a-=p*2*i*d
    b+=p*2*j*d
    c+=p*d*d
  assert (a,b,c)==(r*u,r*v,F(2,3)-r/6)
R=F('.12')
m=36250
s=F('.225')
x=(m+1)*s*s
eps=580000/el(20)+F(1,10**8)
for r in (F('.8'),F('.85'),F(1)):
 risk=16*(F(2,3)-r/6)*(1+3*R)**2*(1/x+3/x**2)/(r*(1-F('.15')**2/8))**2+R**2/el(20)+4*R**2*eps
 print(r,'risk upper ppm',int(risk*10**6)+1)
 assert risk<R**2-4*R**2*eps
a=F(1,32)
assert 6*(8*a+(1+2*a)/3)/(1-2*a)<=8
assert 3*81*3/(1-2*a)<800
assert 32**2/(1-R**2)<2048
