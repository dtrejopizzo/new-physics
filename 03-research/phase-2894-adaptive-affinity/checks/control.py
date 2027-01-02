from fractions import Fraction as F
from math import isqrt
S=10**24
def root(x):
 return F(isqrt(x.numerator*S*S//x.denominator),S)
def floor(x):
 return F(x.numerator*S//x.denominator,S)
def power(x,n,up=False):
 def step(y):return floor(y)+F(int(up),S)
 a=F(1);b=step(x)
 while n:
  if n%2:a=step(a*b)
  b=step(b*b)
  n//=2
 return a
def ber(x,y):
 return root(x*y)+root((1-x)*(1-y))
def target(x):
 return [F('.1501')*x,F('.205')-F('.0349')*x,F('.795')-F('.1152')*x]
t=F('.195');e=F(3,10**9)
N=80000;M=20000
p,q,h,k=map(F,['.188','.192','.99314','.99'])
a=ber(t*h*p,t*k*q)
b=ber(t*h*(1-p),t*k*(1-q))
c=ber(t*h,t*k)
lower=power(min(a,b),N)*power(c,M)
x,y=target(p),target(q)
gap=sum((abs(i-j)-2*e)**2/(root(i+e)+root(j+e)+F(2,S))**2 for i,j in zip(x,y))
upper=power(1-gap/2,N,True)
moment=max(power(sum((i+e)**4/(j-e)**3 for i,j in zip(u,v)),N,True) for u,v in [(x,y),(y,x)])
tail=moment*F(3**6,4**8*4**7)
bound=(lower-upper-tail)*F(4,15)
for name,z in [('input lower',lower),('target upper',upper),('clip upper',tail),('TV lower',bound)]:
 print(name,'floor and next ppb',int(z*10**9),int(z*10**9)+1)
assert bound>F('.00038')
