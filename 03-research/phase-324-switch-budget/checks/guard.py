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
def risk(B,L,m,e):
 N=B*L
 n=N-m
 v=F(11*89,10000)/m+F(1,10000)*N*N/(m*n*(N-1))
 ideal=(D+(L-1)*R**2)/(4*n*G**2*c2)+F(64,100)*v/G**2
 signal=root((e*e+e/n)/(G**2*c2))
 control=F(8,10)*root(e*e+e/m)/G
 return (root(ideal)+signal+control)**2
for delay in (1,5,10,20,40,60,80,100):
 results=[]
 for L in range(20,621,10):
  B=99999//(delay+L)
  for m in (2000,3000,4000,5000,6000):
   results.append((risk(B,L,m,F(1,10000)),B,L,m))
 _,B,L,m=min(results)
 print(delay,B,L,m,100000-B*(delay+L)-1,*[1+int(10**6*risk(B,L,m,F(i,10**6))) for i in (0,50,100,150,200)])
from math import factorial
exp_lower=sum(F(20,3)**i/factorial(i) for i in range(16))
angle=F(24,1000)*F(11,7)**2/exp_lower
assert angle<F(100,10**6)
print('angle contribution upper ppm',1+int(angle*10**6))
assert risk(909,100,2000,F(1,10000))<F(2470,10**6)
assert risk(303,270,2000,F(0))<F(2538,10**6)
theta=F(51,1000)
print('erasure radius ppm',int(F(8,10)*F(3,100)*theta*10**6),'risk floor millionths',int(theta**2*10**6))
