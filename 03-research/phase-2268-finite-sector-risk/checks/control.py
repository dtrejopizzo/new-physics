from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(int(x*10**24))+1,10**12)
def ceil(x):
    return -(-x.numerator//x.denominator)
a=F(4,5)
b=F(1,200)
C=4*b*b*(F(22,7)**2/48)/(F(1,4)-b*b)
def price(k):
    return a*C/(2**k*(1-a*F(4,5)**k))
kl=6*360*price(3)+56*650*price(4)
error=(1-up(kl/2))/2
print('calibration divergence upper ppm',ceil(kl*10**6),'testing error lower ppm',int(error*10**6))
assert 6*360*6+56*650+7*200==50760
n=2*16413
assert 3*16413+1+50760==100000
p=F(17,60)
g=F(63,100)
rho=1-F(1,96)
lower=F(1,12)-F(1,960)
for cap in (F(1,2000),F(1,1000),F(1,500)):
    eta=18*cap
    noise=up(4*(F(1,2)+eta)/(n*p*g*g))
    risk=F(1,48)+4*(noise+eta)**2/(rho/2)**2
    print('timing cap',cap,'upper ppm',ceil(risk*10**6),'coarse lower ppm',int(lower*10**6),'saving ppm floor',(1-risk/lower)*10**6//1)
