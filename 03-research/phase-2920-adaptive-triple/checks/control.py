from fractions import Fraction as F
from math import factorial
for i in range(1,11):
 eta=F(i,10)
 k=eta/(2-eta)
 for j in range(-10,11):
  z=F(j,10)
  for m in range(-10,11):
   x=F(m,10)
   if abs(x*z)==1:continue
   assert (1-x*x)/(1+k*z*x)<=1-k*z*x
   assert (1-z*z)*(1-x*x)<=(1+z*x)*(1+k*z*x)
 d=eta**2/4
 b=eta*(1-eta)/2
 trace=2*d+d+d*d/(d+b)
 assert trace==d*(3+k)
 if i in (4,5,8,10):print('transmission, fixed, adaptive, complete',eta,eta**2/(2-eta),trace,eta**2)
N=100000;R=F('.12');eta=F('.5');a=F('.9')*eta**2
lower=4/(N*a*(3+eta/(2-eta))/4*(1+F(16,35)*R/(1-R))+24/R**2)
def expminus(x):return 1/sum(x**j/factorial(j) for j in range(60))
n=49500;h=F('.0002')
k=a/(a+4*h+4*h*h)
angle=F('.01')
bias=(1-k)**2+angle**2
m=a*k*(1-angle**2/2)
upper=2/((n+1)*a)+6/((n+1)*(n+2)*a*a)+R*R*bias+4*R**2*(2*expminus(n*a)+expminus(1000*m*m/2)+2*N*F(4,2**40))
print('risk floor and ceiling times 1e9',int(lower*10**9),int(upper*10**9)+1)
assert upper<lower
