from fractions import Fraction as F
from math import factorial
D=13+2*(3*F(22,7))**2
k=F(98,100)
assert 1-D/140**2>F(989,1000)>k
l=1-k/F(989,1000)
assert l>F(9,1000)
q=k*F(9,10)
v=q*q
m=10000
n=100000-2*m
err=F(2,1000)
r=F(6,100)
sqrt2=F(1415,1000)
assert sqrt2**2>2
cos=1-2*((r+err)/v)**2
assert cos>0
score=v*cos/sqrt2-err
threshold=F(52,100)
assert score>F(54,100)
assert n*(threshold-F(1,2))**2/2==16
assert m*r*r/2==18
assert sum(F(16**i,factorial(i)) for i in range(55))>8000000
assert sum(F(18**i,factorial(i)) for i in range(60))>60000000
risk=2*sqrt2*(F(1,100)+err)/v
assert risk<F(44,1000)
print("minimum joint visibility",v,"pilot risk upper",risk)
print("held-out score lower",score,"false alarm below 1/8000000")
print("miss bound",F(4,60000000)+F(1,8000000))
