from fractions import Fraction as F
n=0
for i in range(17):
 k=F(i,16)
 for j in range(9):
  a=F(j,16)
  b=k/4
  assert (1+a)*(k-k*a)-b*b==(1-a)*(k+k*a)-b*b
  for t in range(-12,13):
   v=F(t,12)
   r,s=(1-v*v)/(1+v*v),2*v/(1+v*v)
   d=a*r*r+2*b*r*s-k*a*s*s
   assert d*d*(1+k)<=18*(a*a+2*b*b+k*k*a*a)*(r*r+k*s*s)
   n+=1
assert sum(F(1,i*(i+1)) for i in range(1,101))==F(100,101)
print(n,'path controls and telescoping mass verified')
