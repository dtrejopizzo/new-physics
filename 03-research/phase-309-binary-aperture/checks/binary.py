from fractions import Fraction as F
from math import isqrt
def up(x):return F(isqrt(int(x*10**24))+1,10**12)
D=F(1,2*F(314,100))
b=D/36
a0=F(7,44)*(1-F(1,36))
c=up(4*D*b/3)
R=D*(F(4,45*320)+F(1,7*448*36))
T=8*up(b*R/15)+2*R
L=F(64,100)
def bound(h):
 e=R+h*T
 err=T+4*c*e
 I=L*(4*h*c*c+err)**2/(F(9,100)-L*e)
 for j in range(1000):
  x,y=F(j,1000),F(j+1,1000)
  p=max(0,(a0-D*b)*x-2*h*c)
  assert p<F(1,2)
  z=min(y,max(x,F(1,2)))
  slope=2*c*up(z*(1-z))+2*h*c*c+err
  I=max(I,L*slope**2/(F(9,100)+L*(p*(1-p)-e)))
 return I
mid,outer=bound(F(1,4)),bound(F(1,2))
assert mid<outer
risk=1/(50000*(mid+outer)+4*F(22,7)**2)
print('Fisher ceilings in millionths',int(mid*10**6)+1,int(outer*10**6)+1)
print('MSE lower millionths',int(risk*10**6))
# direct ideal binary port, balanced sign schedule
cmin2=F(65,66)*F(67,840)*(1-F(64,1000)*F(3,5))**2/(9*F(22,7)**2)
ideal=(D+b)/(2*100000*cmin2)
print('Noiseless upper millionths',int(ideal*10**6)+1)
assert risk>F(1633,10**6) and ideal<F(1002,10**6)
assert F(1529,1633)<F(937,1000)
