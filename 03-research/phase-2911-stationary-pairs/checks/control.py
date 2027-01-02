from fractions import Fraction as F
from math import factorial
p=F(9,10)
d=1-p/2
eta=F(4,5)
S=[]
for sign in (-1,0,1):
 v=1-p+p*p/12+p*(1+sign)/6
 S.append(v)
 assert 0<v<d
 m=eta*(v+2*(1-eta)*(d-v))
 I=eta*eta*v*v/m
 print('cos, vacancy, singles, center Fisher along selected axis',sign,v,m,I)
assert S==[F(67,400),F(127,400),F(187,400)]
T=2**24
assert F(16*8,9*T)<F(1,512)**2
ceiling=eta**2/2
floor=eta**2*(2*p/3-F(8,512))
t=F(347,1000)
for gap in (t-ceiling,floor-t):
 assert gap>0
 x=40000*gap**2/2
 assert sum(x**j/factorial(j) for j in range(50))>1000000
print('Gaussian ceiling, alternative floor, threshold',ceiling,floor,t)
print('40000 trials each error below 1/1000000')
e=F(4,512)
for v in S:
 m=eta*(v+2*(1-eta)*(d-v))
 b=eta*v/2
 lo=2*(b-e)**2/(m/2+e)
 hi=2*(b+e)**2/(m/2-e)+4*e**2/(1-m-2*e)
 print('finite Fisher millibounds',int(1000*lo),int(1000*hi)+1)
