from fractions import Fraction as F
n=0
for i in range(1,21):
 r=F(i,20)
 for l in range(1,21):
  for j in range(41):
   k=F(j,2)
   if k*r*l<=1+r*l:
    assert 1+k*r*l<=2*(1+r*l)
   else:
    assert k>1 and (1+k*r*l)/k**2<=1+r*l
    assert 1/(k*k*r*r*l)<=l/(1+r*l)**2<=1/(4*r)
   n+=1
for a in range(11):
 for b in range(11):
  for e in range(-5,6):
   pick=a if a+e>=b-e else b
   assert max(a,b)-pick<=2*abs(e)
print(n,'branch checks and 1331 selection checks')
