from fractions import Fraction as F
from math import factorial
def lower_exp(x):
    return sum(x**j/factorial(j) for j in range(41))
n=50000
p=F(8,100)
q=2*p/3
w=F(98,100)
assert lower_exp(F(694,1000))>2
for loss,odds in [(F(5,100),125),(F(8,100),10**10)]:
    exponent=n*q*w*loss/4-40*F(694,1000)
    assert lower_exp(exponent)>odds
floor=1-80/(n*q*w)
assert floor>F(938,1000)
den=floor*F(99,100)**4
assert (1-floor)*(1-w)/w<F(13,10000)
assert (1-floor)**2*(1-w)/(n*w)<F(5,100000)**2
v=F(16,100)/(q*w)
assert (24/(1-p)+v)/n<F(242,10000)**2
risk=(F(2585,100000)/den)**2+F(4,10**10)
assert risk<F(83,100000)
t=F(64,1000)
exponent=n*t*t/(2*(12/(1-p)+v+40*t/3))
assert lower_exp(exponent)>400
assert (t/F(965,1000)+F(16,1000)+F(13,10000))/den<F(94,1000)
print('risk below',risk,'tail exponent',exponent)
assert risk<F(78,100000)
assert lower_exp(F(4))>F(600,23)
assert lower_exp(F(3))>20
assert F(19,20)*49500*q-40*3>2300
assert 500*12/(n*(1-p))>F(13,100)
assert F(24,1)/(n*(1-p))*100< F(6,100)
