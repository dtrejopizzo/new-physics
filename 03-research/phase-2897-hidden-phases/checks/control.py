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
N,M=80000,20000
p,t,h,k,A,d=map(F,['.18','.195','.992','.84227608551','2.60289','.002'])
r=t*h
C=max((1-k*p)**2/(p*(1-r*p)),(1+k*(1-p))**2/((1-p)*(1-r*(1-p))))
def residual(z):
 f=p+(1-2*p)*z
 return C*f*(1-r*f)-(1-2*z-k*f)**2-A*A*z*(1-z)
assert min(residual(0),residual(1),4*residual(F(1,2))-residual(0)-residual(1))>=0
J=2*d*d*C/p
lower=power(1-d*d*r*C/(1+root(1-J)),N)*power(ber(r*(1-d*k),r*(1+d*k)),M)
def target(w):
 u=1-w*d*k
 q=p+w*d/u
 c=w*d*A/u
 assert F('.99')<=h*u<=1 and 4*q*(1-q)>c*c
 return [F('.1501')*q,F('.205')-F('.0349')*q]+[(F('.795')-F('.1152')*q+s*c*root(F('.00095')))/2 for s in (-1,1)]
x,y=target(-1),target(1)
e=F(4,10**9)
assert all(min(i,j)>e and abs(i-j)>2*e for i,j in zip(x,y))
gap=sum((abs(i-j)-2*e)**2/(root(i+e)+root(j+e)+F(2,S))**2 for i,j in zip(x,y))
upper=power(1-gap/2,N,True)
moment=max(power(sum((i+e)**4/(j-e)**3 for i,j in zip(u,v)),N,True) for u,v in [(x,y),(y,x)])
tail=moment*F(3**6,4**8*4**7)
bound=(lower-upper-tail)*F(4,15)
for name,z in [('input lower',lower),('target upper',upper),('clip upper',tail),('TV lower',bound)]:
 print(name,'floor and next ppb',int(z*10**9),int(z*10**9)+1)
assert bound>F('.000632542')
