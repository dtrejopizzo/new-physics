from fractions import Fraction as F
A,B=F(65,66),F(67,840)
al,au=F(152,1000),F(157,1000)
bl,bu=B*(F(1,3)-F(48,5000))*7/44,B*50/(3*314)
c2=A*B*(1-F(64,1000)*3/5)**2/(3*F(22,7))**2
from math import isqrt
def root(x):return F(1+isqrt(x*10**24//1),10**12)
D=F(1958,10000)+F(82,100)**2*F(11,10)*(au+bu)
G=F(78,100)
R=F(2,100)*(1-F(9,10)*(al+bl))
def risk(B,L,m,d,tau,power):
 N=B*L
 n=N-m
 v=F(11*89,10000)/m+F(1,10000)*N*N/(m*n*(N-1))
 ideal=(D+(L-1)*R**2)/(4*n*G**2*c2)+F(64,100)*v/G**2
 def expmin(x):
  from math import factorial
  return sum(x**i/factorial(i) for i in range(24))
 x=F(power,tau)
 delta=F(11,7)**power/expmin(x*d)
 e=F(B,n)*(2 if power==1 else 6)*delta/(1-1/expmin(x))
 return e,(root(ideal)+root((e*e+e/n)/(G**2*c2)))**2
for tau in (2,3,4,5,6,7,8,9,10,11):
 for p in (1,2):
  r,d,L,B,e=min((r,d,L,B,e) for d in range(5,65) for L in range(100,301,20)
    for B in [99999//(d+L)] for e,r in [risk(B,L,2000,d,tau,p)])
  print(tau,p,d,L,B,1+int(e*10**6),1+int(r*10**6))
