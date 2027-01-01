from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(101))
def ceil(x):
    return -(-x.numerator//x.denominator)
q=F(17,20)
v,V=F(89,100),F(91,100)
g=F(68,100)
g0=F(697,1000)
eps=F(1,100)
assert F(7745,10000)**2<F(3,5)<F(7746,10000)**2
low=v*(F(7745,10000)-eps)
high=V*(F(7746,10000)+eps)
assert g<=low and low>=g0*F(975,1000) and high<=g0*F(1025,1000)
N=100000
pilot=8500
n,m=1050,25000
def short(T,k):
    mu=T*q/3
    assert k<mu
    return tail((mu-k)**2/(2*mu))
bad=short(pilot,2*n)+short(N-pilot,m)+4*tail(n*g*g/16)
K=F(22,21)/g
second=K**2*2/n
sixth=K**6*(2*(15+F(100,n)+F(16,n*n))+6*(3+F(4,n)))/n**3
bias=2*second*F(1,40)**2+sixth/18
upper=1/(m*g0*g0)+bias+4*bad
lower=1/(1+N*q*V*V*F(7,45))
print('bad event upper ppb',ceil(bad*10**9))
print('risk upper and lower units 1e-9',ceil(upper*10**9),int(lower*10**9))
print('savings floor ppm',int((1-upper/lower)*10**6))
assert upper<lower
# Refined bound using every second-stage arrival and the fourth moment.
fourth=K**4*(8+F(8,n))/n**2
bias2=second/1600+fourth/120+sixth/36
M=N-pilot
mu=M*q/3
bad2=short(pilot,2*n)+short(M,1)+4*tail(n*g*g/16)
inv=1/mu+3/mu**2
upper2=inv/g0**2+bias2+4*bad2
radius=F(6832,10000)
assert radius**2>=F(7,15)
lower2=1/(1+N*q*V*V*(radius+eps)**2/3)
print('refined bad event upper ppb',ceil(bad2*10**9))
print('refined uniform upper and lower units 1e-9',ceil(upper2*10**9),int(lower2*10**9))
print('uniform savings floor ppm',int((1-upper2/lower2)*10**6))
assert upper2<lower2
