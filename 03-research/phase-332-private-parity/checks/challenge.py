from fractions import Fraction as F
from itertools import product
# Any signal weight q. Worst signed electronics on each context.
for q in (F(1,4),F(1,2),F(3,4),F(1)):
 best=0
 for a in product((-1,1),repeat=4):
  for b in product((-1,1),repeat=4):
   v=sum(abs(1-q+q*(-1)**(x*y)*s*t*a[2*x+i]*b[2*y+j])
         for x,y in product(range(2),repeat=2)
         for i,s in enumerate((-1,1)) for j,t in enumerate((-1,1)))/16
   best=max(best,v)
 assert best==1-min(q,1-q)/2
 print(q,best)
n=50000
p=F(325,10000)+F(17,9000)
d=F(45,1000)
z=F(13,10)
angle=beta=F(1,5)
loss=angle**2/4+angle**2/(16*beta)
e=F(99,100)
assert 2*7071**2<10000**2<2*7072**2
mu=e**2*((1-2*d)*F(7071,10000)*(1-loss)-d*F(7072,10000)*beta)
alt=(1+mu)/2-F(2,100)
print('ideal and challenged mean lower ppb',int(mu*10**9),int(alt*10**9))
# Chernoff bound via rational tilts
def tail(mean,threshold,r):
 a=(1+mean)/2
 count=n*(1+threshold)/2
 assert count.denominator==1 and (r-1)*(threshold-mean)>0
 return (1-a+a*r)**n/r**int(count)
bad=2*(1+p*(z-1))**n/z**int(n*d)
threshold=F(768,1000)
null=tail(F(301,400),threshold,F(108,100))
miss=tail(F(785,1000),threshold,F(92,100))+bad
assert alt>F(785,1000)
print('ceilings per billion',1+int(null*10**9),1+int(miss*10**9))
private=tail(F(3,4),threshold,F(109,100))
print('private ceiling per billion',1+int(private*10**9))
