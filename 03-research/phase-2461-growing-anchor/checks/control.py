from fractions import Fraction as F
for i in range(1,50):
 s=F(i,100)
 for b in range(2,33):
  p=max(4*s+1+F(1,b),2*s+2)
  assert (p==2*s+2)==(b*(1-2*s)>=1)
  assert 1+2*F(1,b)-2-p+4*s<=-2*s
for a in range(21):
 for t in range(1,13):
  for q in range(1,25):
   f=t*t
   u=max(t,q)
   v=max(t,a)
   assert (F(a,u)-F(a,v))**2<=F((q*q-a*a)**2,f*v*v)
print('1519 depth checks and 6048 clipped-ratio checks')
