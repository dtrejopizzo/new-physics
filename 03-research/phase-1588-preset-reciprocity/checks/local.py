from fractions import Fraction as F
from itertools import product
assert 360*15*4+19510*4+180*2==100000
s=F(216,1000)*F(81,100)**2/120+F(7804,10000)*F(458,1000)/32
assert s==F(12350455,10**9)>F(111,1000)**2
for a,b,c,d in product(range(-3,4),repeat=4):
 assert (a*a+b*b-c*c-d*d)**2+4*(a*c+b*d)**2==(a*a+c*c-b*b-d*d)**2+4*(a*b+c*d)**2
for i in range(-50,51):
 t=F(i,10)
 x,y=(1-t*t)/(1+t*t),2*t/(1+t*t)
 assert x*x+y*y==1
 assert 2*x*x-1==x*x-y*y and (x+y)**2-1==2*x*y
print('trials',100000,'energy',s,'gap tests',7**4,'lines',101)
