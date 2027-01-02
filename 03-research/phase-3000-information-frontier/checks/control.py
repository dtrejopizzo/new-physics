from fractions import Fraction as Q
eta=mu=Q(97,100)
mu=Q(98,100)
p=Q(99,100)
c,s=Q(12,13),Q(5,13)
assert c*c+s*s==1
k2=((p*p+(1-p)**2)*mu)**2/2
q=(eta/(2-eta))**2
u=eta*(2-eta)/2
assert Q(556,1000)**2<q*q*k2*c*c<Q(557,1000)**2
f=k2*s*s/(1-k2*c*c)
base=q*f/2
A=B=off=Q(0)
for i in (-1,1):
 for j in (-1,1):
  for y in (-1,1):
   m=c+y*mu*i*j*s*s
   da=-i*s+y*mu*c*j*s
   db=y*mu*i*s*c
   w=q*k2/(16*(1-k2*m*m))
   A+=w*da*da
   B+=w*db*db
   off+=w*da*db
B+=base
assert not off and min(A,B)>base
def interval(x):
 n=x*1000000
 return (int(n),int(n)+1)
for r in (base,A,B,A/base,B/base,u*u*base,u*u*min(A,B)):
 print(interval(r),'millionths')
