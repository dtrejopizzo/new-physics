from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(90))
def bern(n,t,v):
    return tail(n*t*t/(2*(v+t)))
n=14400
m=35000
assert 3*18600+44200==100000
r=F(16,100)
assert F(314,100)-F(182,1000)/r>2
x=24*r*(F(1,6)-F(1,6)**3/6)**2
H=F(84,100000)
y=4*H/r
gap=F(2,1000)
assert x>y and x/2>gap+2*H and (x/2-gap-2*H)**2>x*y
p=F(25,100000)
assert (F(167,10000)-F(8,10000))**2>p
rank=tail(m*p)*(1+m*p/(1-p))
bad=6*bern(n,F(50,1000),2)+bern(n,F(77,1000),6)
assert F(245,1000)*F(997,1000)>F(244,1000)
short=3*tail(2*F(480**2,18600))+bern(44200,F(360,44200),F(16,100))
miss=short+6*bern(n,F(34,1000),F(102,100))+64*bern(n,F(105,1000),6)+(m*F(1,10**6))**2/2
print('false ppm',1+int(10**6*(F(2,1000)+max(rank,bad))))
print('miss ppm',1+int(10**6*miss))
assert F(2,1000)+max(rank,bad)<F(5,1000) and miss<F(5,1000)
