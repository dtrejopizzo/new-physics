from fractions import Fraction as Q
from math import factorial
A=Q(80,3)
B=Q(26,5)
pi=Q(22,7)
assert 4*pi*pi*B<210 and 4*pi**3*B<650
assert 650+4*B*17*12+Q(5,2)*A*73+Q(9,4)*A**2*12+A**3*Q(16,5)/8<38000
lo=sum(Q(10**i,factorial(i)) for i in range(41))
hi=lo+Q(10**41,factorial(41))/(1-Q(10,42))
a,b=1/hi,1/lo
assert 1-b>Q(9999,10000)
c=160
p=2*(Q(210**2,5*6**6*c**5)+Q(38000**2,(6*c)**6))/Q(9999,10000)
s=Q(62,10**6)
assert p<s**2
root=Q(6737,10**6)
assert root**2<a and root>2*s
lower=(1-b)**2/(1-b+b*16*p*(1+15*b))
upper=1-(root-2*s)**2
assert lower<upper<1 and upper/lower-1<Q(2,10**6)
print('mean residual occupation per rail <',s**2)
print('signal fraction floor ppb',lower*10**9//1)
print('assisted fraction ceiling ppb',-(-upper*10**9//1))
print('relative gain ceiling ppb',-(-(upper/lower-1)*10**9//1))
