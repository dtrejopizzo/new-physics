from fractions import Fraction as F
from itertools import product
for v,u,r,h in product([F(1,64),F(1,10000)], [F(99,100),F(1)], [F(1,2),F(9,10)], [F(0),F(9,10),F(1)]):
 t=u*r
 s=u*(1-r)*h
 z=t+s
 delta=1-z
 c=F('.99')-v+F('.005')*(1-t)
 L=v+c*delta
 mass=v*z+(F('.99')-v)/2*2*z*delta+F('.01')/4*2*z*delta*(1-t)
 assert mass==z*L
 base=t*v*v/(v+c*(1-t))
 bucket=t*v*v/L
 full=z*v*v/L
 assert base<=bucket<=full<=v
 assert bucket*z==full*t
 assert v+c*(1-t)*(1-s/(1-t))==L
 if h==1 and u==1: assert full==v and bucket==t*v
 if v==F(1,64) and u==1 and r==F(1,2):
  print('efficiency',h,'bucket',bucket,'full',full)
