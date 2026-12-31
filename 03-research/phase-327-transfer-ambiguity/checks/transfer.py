from fractions import Fraction as F
A,B=F(65,66),F(67,840)
al,au=F(152,1000),F(157,1000)
bl,bu=B*(F(1,3)-F(48,5000))*7/44,B*50/(3*314)
c2=A*B*(1-F(64,1000)*3/5)**2/(3*F(22,7))**2
from math import isqrt
def root(x):return F(1+isqrt(x*10**24//1),10**12)
D=F(1958,10000)+F(78,100)**2*F(11,10)*(au+bu)
G=F(78,100)
R=F(2,100)*(1-F(9,10)*(al+bl))
from math import factorial
from functools import lru_cache
@lru_cache(None)
def tail(t,d,p):
 x=F(p,t)
 def low(z):return sum(z**i/factorial(i) for i in range(24))
 return (F(11,7)**p/low(x*d))/(1-1/low(x))
def risk(t,d,L):
 B=99999//(d+L)
 N=B*L
 m=2000
 n=N-m
 v=F(11*89,10000)/m+F(1,10000)*N*N/(m*n*(N-1))
 tv=(F(24,1000)+F(11,10)*S)*tail(t,d,2)
 q=G**2*c2*eta**2
 noise=(n*D+B*tv)/(4*n*n*q)
 common=L*R**2/(4*n*q)+F(64,100)*v/G**2
 bias=B**2*tv**2/(n*n*q)
 return noise+(root(common)+root(bias))**2
for prob in (F(99,100),F(98,100),F(97,100)):
 eta=prob**3
 s,S=eta*(al+bl),eta*(au+bu)
 D=F(1958,10000)+G**2*F(11,10)*S
 R=F(2,100)*(1-F(9,10)*s)
 L,U=eta*F(28,1000),eta*F(3,100)
 h=F(2,5)
 g=F(4,5)
 best=0
 for j in range(100,141):
  k=F(j,10000)
  assert k*h<F(1,100)
  # H=H0+R theta^2+4k^2 c^2 theta^4
  Rlo=-k*k*(1-2*s)+2*k*L-g*g*U*U-4*k*k*au*bu
  Rhi=-k*k*(1-2*S)+2*k*U-g*g*L*L
  H0=F(1,100)+F(8,100)*s
  Rhi=max(Rhi,0)
  H1=F(1,100)+F(8,100)*S+g*g*au*bu+Rhi*h*h+4*k*k*U*U*h**4
  H0+=min(0,Rlo)*h*h
  Hprime=2*h*max(abs(Rlo),Rhi)+16*k*k*U*U*h**3
  Mprime=8*k*U*h
  x=g*U-k*(1-S)
  assert g*L>k*(1-s)
  p=(F(1,5)+g*s)/2-H1-x*h
  z=1-F(1,5)-g*S-4*k*U*h*h
  assert min(p,z)>0
  I=2*(x*x+(Mprime/2+Hprime)**2)/p+Hprime**2/H0+(Mprime+Hprime)**2/z
  C=k*k/(F(9,100)*F(91,100))
  lower=1/(100000*max(I,C)+(F(22,7)/h)**2)
  both=1/(100000*max(I,2*C)+(F(22,7)/h)**2)
  best=max(best,(both,j)) if best else (both,j)
 print(prob,eta,best[1],int(best[0]*10**6))
 for t in (3,5,8,10):
  r,d,l=min((risk(t,d,l),d,l) for d in range(10,65) for l in range(100,321,10))
  print(t,d,l,99999//(d+l),1+int(r*10**6))
# Opposite slopes under pre-switch capture imbalance
theta=F(55,1000)
ratio=2*theta*F(3,100)/(al+bl)
assert ratio<F(1,40)
print("relative imbalance ppm upper",1+int(10**6*ratio),"risk floor millionths",int(theta**2*10**6))
