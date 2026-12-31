from fractions import Fraction as F
from itertools import product
lo,hi=F(89,100),F(91,100)
bmax=(hi**2-3*lo/4+F(1,4))/4
cmax=hi*(1-3*lo/4+hi**2/4)/4
assert lo**2-3*hi/4+F(1,4)>0
assert 4*bmax*cmax < lo**3*(1-hi**3)
def direct(t,z,n):
 total=0
 for spins in product((-1,1),repeat=3*n):
  wt=F(1,2)
  for u,v in zip(spins,spins[1:]):wt*= (1-t*u*v)/2
  for i in range(0,len(spins),3):
   u,v,w=spins[i:i+3]
   wt*=1+(z-1)*(F(1,2)+(4*u+3*v+w)*F(1,16))
  total+=wt
 return total
for t in [lo,F(9,10),hi]:
 for z in (F(1,2),F(2),F(13)):
  a=(1+z)/2
  h=z-1
  b=(t**2-3*t/4+F(1,4))/4
  c=-t*(1-3*t/4+t**2/4)/4
  x,y=1,0
  for j in range(1,4):
   x,y=a*x+h*c*y,h*b*x-a*t**3*y
   assert x==direct(t,z,j)<=a**j
print('direct checks',27)
for size in (500,1000):
 n=100000
 p=(n//size)*F(3,2)**size/2**(2*size//3+1)
 def ceil(v):return -(-v.numerator//v.denominator)
 print(size,size*2,ceil(p*10**25),ceil(2*n*p*10**25))
 assert 2*n*p < n*F(2747,10**9)
