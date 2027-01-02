from fractions import Fraction as F
from math import comb,factorial
u=1-F(38,1000)*F(6,7)
assert 392*u**400*(1+F(6,700000)/u)**11800<F(8,10000)
assert 8*F(101,100)**11800*F(4,5)**600<F(2,10**6)
assert 8*comb(11800,3)*F(1,50000)**3<F(18,1000)
k=1170
m=10800*F(124,1000)
assert (m-k)**2/(2*m)>10
assert sum(F(10**i,factorial(i)) for i in range(25))>20000
t=F(42,100)
l=F(175,136)
b=F(655,100000)+F(5,2)*F(5,100)*F(26,1000)*400/k
v=(F(100,288)+F(400,128))*(1/l**2+F(5,100)**2)/k
root=F(289,10000)
assert ((1-t*F(180,175))*F(4,100))**2+t*t*v<root**2
risk=((root+t*b)**2+F(402,10**6)*F(4,100)**2+F(8,10000)*F(8,100)**2)/(1-F(12,100)**2)
assert risk<F(107,100000)
assert risk+F(18,1000)*F(16,9856)<F(11,10000)
assert (10800*132-400*12)>11800*120
x=F(94400,8)*F(25,1000)**2
assert 1/sum(x**i/factorial(i) for i in range(25))+F(802,10**6)<F(15,10000)
print("accepted loss contribution upper",risk,"forced under availability",risk+F(18,1000)*F(16,9856))
