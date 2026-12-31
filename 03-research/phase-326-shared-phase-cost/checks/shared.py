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
@lru_cache(None)
def phasecost(t,u,d):
 def low(z):return sum(z**i/factorial(i) for i in range(24))
 return F(22,7)/low(F(d,u))+4*tail(F(t*u,t+u),d,1)*F(11,7)
def risk(B,L,d,t,u):
 m=2000
 N=B*L
 n=N-m
 v=F(11*89,10000)/m+F(1,10000)*N*N/(m*n*(N-1))
 a=tail(t,d,1)
 even=6*tail(t,d,2)
 phase=phasecost(t,u,d)
 tv=even+phase
 noise=(n*D+B*tv)/(4*n*n*G**2*c2)
 common=F(L)*R**2/(4*n*G**2*c2)+F(64,100)*v/G**2
 odd=B*(4*a)**2/(4*n*n*G**2*c2)
 bias=B**2*tv**2/(n*n*G**2*c2)
 return noise+(root(common+odd)+root(bias))**2
for t,u in [(5,5),(8,4),(8,8),(9,9),(10,5),(10,10),(12,6),(14,7)]:
 r,d,L,B=min((risk(B,L,d,t,u),d,L,B) for d in range(10,101) for L in range(120,401,10) for B in [99999//(d+L)])
 print(t,u,d,L,B,1+int(r*10**6))
