from fractions import Fraction as F
from math import factorial
pi=F(22,7)
tail=(2*pi)**4/(3*1000**4)
eta=F(998,1000)
a=F(4,100)
s=eta*(1-tail)*(1-a*a/2)**2
gain=s**3*(1-2*a*a)
eps=9*tail/(1-eta)+F(1,100000)
x=F(9,1024)
d=(x-F(1,256))/2
t=F(240,100000)
bias=(1-gain)*x
margin=t-bias/2-eps
V=(F(1,9)+2*x*(F(2,3)+F(1,32))/4)/3
E=66666*margin**2/(2*(V+x*x+eps+F(2,3)*margin/3))
print('gain floor ppm',gain*10**6//1,'TV ceiling ppb',eps*10**9//1+1,'exponent floor millesimal',E*1000//1)
assert margin>0 and sum(E**i/factorial(i) for i in range(24))>100
print('radius',(d+t)/2)
