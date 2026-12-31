from fractions import Fraction as F
from math import isqrt
N=100000
def up(x): return F(isqrt(int(x*10**16))+1,10**8)
def ppm(x): return -(-10**6*x//1)
for g in (F(1,10),F(12,100)):
    p=(up(F('.036'))+g*g/2)**2+g*g
    lower=(2-up(F(4,3)))*(1-N*p**4/2)
    assert lower>F('.397362')
    print('coupling',g,'retention upper ppm',ppm(p),'risk lower ppm',int(lower*10**6))
# sum of eight parallel couplings and their slopes
peak=F(35,2)
assert 8*peak==140 and 8*4*peak**2<=8*70**2
duration=(F(11,7)+F(1,4))/peak
s=(1-F(7,2)*duration/4)**2
a=s**4
noise=F(1,10)
v=4*(4*((1+noise)/2+F('.002')/a)/(a*(1-noise)**2))-1
k=30
n=N//k
risk=4*(v/n+F(40,12*k*k))
x=F(314,800)
lower=x*x/3-x**4/60
print('memory survival lower ppm',int(s*10**6),'fourfold lower ppm',int(a*10**6))
print('attempts',k*n,'passive upper ppm',ppm(risk),'eight bin lower ppm',int(lower*10**6))
assert risk<lower
