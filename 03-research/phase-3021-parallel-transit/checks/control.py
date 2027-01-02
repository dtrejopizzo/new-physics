from fractions import Fraction as Q
from math import factorial
tau=a=Q(1,10**5)
beta=Q(6,10**11)
pi=Q(22,7)
theta=pi+Q(1,1000)
mu=Q(541,1000)*Q(6,5)**2
first=Q(118,100)
second=Q(65,10)
assert mu**2+mu<first**2
assert mu<Q(89,100)**2 and first*(mu+2+3*Q(89,100))<second
L=4*theta*first/tau
D=(8*pi*theta*first+16*theta**2*second)/tau**2
e=beta*(tau+a)*(24/a**2+8*L/a+D)
p=24*beta*tau/a**2
c=2*p
v=(Q(32,1000)+e+p)**2+c
tag=Q(573,1000)-1260*a-2*e-3*p
assert tag>0
gain=Q(997,1000)**2*Q(98,100)**4*Q(707,1000)*(tag**2-2*c)
g=Q(181,1000)
assert gain>g
m,n=22500,27500
N=m+n
assert 2*N==100000
x=m*g*g/64
hi=(Q(2,n)+Q(2,m))/(3*g/4)**2+4/sum(x**j/factorial(j) for j in range(21))
# (1-v^2)^(2N) grouped Bernoulli
assert 2*N%100==0 and 1000*v*v<1
lo=(1-1000*v*v)**100
fish=n*g*g/(N*2*v*v)
print("e p c v upper ppb",*(u*10**9//1+1 for u in (e,p,c,v)))
print("gain lower ppm",gain*10**6//1,"risk lower upper ppm",lo*10**6//1,hi*10**6//1+1)
print("risk ratio above",lo//hi,"Fisher factor above",fish//1)
print("carrier per pair",1/(2*beta),"energy excess upper",8*beta*pi*pi/(3*a*a)//1+1)
assert lo>51*hi and fish>1000
assert 1/(2*beta)+8*beta*pi*pi/(3*a*a)<Q(625000000000,74)
assert 2*pi/tau<629000 and 2*pi**2/tau**2<2*10**11
