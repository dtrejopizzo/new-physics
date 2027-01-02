from fractions import Fraction as F
from math import factorial
eta=F(4,5)
p=F(91,300)
e=F(16,50000)
# directional errors for coordinate tests on signal one-count slopes
d=F(2,50000)
floor=F(11,60)-e
lower=(F(16,100)-e)/(F(13,100)+e)
def ratio(s):
    return eta*s/p/(1-e/F(11,60))+d/floor
assert ratio(F(463,1000))<lower
need=max((F(16,100)+2*e)/(eta-2*d)*(p+e)/(F(13,100)-e), 4*(F(16,100)+2*e)/(2*(eta-2*d)))
assert need<F(472,1000)
assert p*F(16,100)/eta/F(13,100)==F(7,15)
def sine(x,n):
    return sum((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range(n))
assert sine(F(98,100)**2/2,5)<F(463,1000)
assert sine(F(1,2),4)>F(472,1000)
b=F(3,10)
s=F(1,200)
g=eta*s+d
assert b*g<floor/100
loss=b*b*g*g/(F(99,100)*floor)
risk=b*b*(1-10000*loss)**20
assert 10000*loss<1 and risk>F(12,100)**2
print('necessary sine above 0.463, sufficient 0.472')
print('short hold RMS exceeds 0.12')
