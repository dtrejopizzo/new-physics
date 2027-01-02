from fractions import Fraction as F
def trace(law):
 assert sum(p for p,b in law)==1 and sum(b for p,b in law)==0
 return sum(b*b/p for p,b in law if p)
for i in range(1,101):
 h=F(i,100);l=1-h
 for j in range(101):
  t=F(j,100)
  # Conditional qubit transverse radii squared in both sectors.
  assert 4*t*(1-t)<=1
  for r in (t,1-t):
   assert h*h*r/2+h*l/2==h*(h*r+l)/2
 d=h*h/4
 assert trace([(d,d),(h/2-d,-d),(h/2-d,-d),(1-h+d,d)])==h*h/(2-h)**2
 law=[(l*l,0),(h*l,0)]
 for sign in (-1,1):
  law.extend([(d,sign*d),(h*(2-h)/4,-sign*d)])
 assert trace(law)==h*h/(2-h)
 if i in (40,64,80,100):
  print('eta and trace k=1..4',h,0,h*h/(2-h)**2,h*h/(2-h),h*h)
