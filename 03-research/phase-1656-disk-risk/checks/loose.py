from fractions import Fraction as F
from math import factorial,comb
N=50000
q=F(factorial(16)**2,9*comb(32,16)*33*16**33)+F(1,2**90)
assert 4*N*q<F(1,10**16)
pi2=F(22,7)**2
for j in (10,15,17,19,22):
 R=F(j,100)
 L=4/(F(22,19)*(1+(F(2,3)-4/pi2)*R**2/(1-2*R**2))+2*pi2/N/R**2)
 for a in (9900,9990,9999,10000):
  H=F(1,2)+F(a,10000)**2/10
  s=500
  v=F(1,4*s)
  U=(H+F(s,N))/H**2+(H+2*v+12*N*R**2*v**2)/(H-2*v)**2+8*N*R**2*4*N*q
  print(j,a,int(L*10**6),-(-U*10**6//1),int((1-U/L)*10**6//1))
  if j==17 and a==9990: assert U<L
