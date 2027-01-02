from fractions import Fraction as F
for a in range(21):
 for b in range(1,21):
  for j in range(1,11):
   t=F(b,20)
   l=F(a,20)
   x=F(j,10)
   y=l*x/(l*l+t*t)
   assert (x-l*y)**2+t*t*y*y==x*x*t*t/(l*l+t*t)
for k in range(1,1001):
 assert F(1,8*k)*2*k==F(1,4)
for i in range(1,50):
 s=F(i,100)
 p=max(4*s+F(3,2),2*s+2)
 assert 2-p<=-2*s and F(3,2)-p<=-4*s
 assert (max(2-p+2*s,2*s-1)<0)==(s>F(1,4))
print('4200 spectral fits, 1000 Schur costs and 49 powers')
