from fractions import Fraction as F
for i in range(1,50):
 s=F(i,100)
 p=max(4*s+F(3,2),2*s+2)
 assert 2-p<=-2*s and 2-p<=F(1,2)-4*s
 assert (s<F(1,4))==(1-4*s>0)
for k in range(1,101):
 n=1024*k*k+73
 assert n//(128*k*k)*64*k*k<=n//2
for j in range(1,41):
 t=F(j,10)
 prod=1
 total=0
 for k in range(1,11):
  u=(t/k)**2
  prod*=1+u
  total+=u
  assert prod>=1+total
print('49 powers, 100 allocations and 400 product inequalities')
