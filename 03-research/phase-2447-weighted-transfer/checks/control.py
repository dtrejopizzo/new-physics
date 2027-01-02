from fractions import Fraction as F
n=0
for i in range(1,9):
 e=F(i,16)
 for j in range(9):
  t=F(j,20)
  a,b=(1-t*t)/(1+t*t),2*t/(1+t*t)
  R=((1-2*e)*a*b)**2
  for l in range(17):
   x=e+(1-2*e)*F(l,16)
   A=x*a*a+(1-x)*b*b
   c=(2*x-1)*a*b
   assert e<=A<=1-e and c*c<=R and c**4*e**2<=R**2*A*(1-A)
   for m in (1,4,16,64):
    def score(k):
     return max(F(1,k),c*c/(1+k*A))
    assert score(m)/2<=score(2*m)<=score(m)
    n+=1
print(n,'weighted scale and noisy-bit checks')
