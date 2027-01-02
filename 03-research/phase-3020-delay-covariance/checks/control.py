from fractions import Fraction as Q
from math import factorial
pi=Q(22,7)
tau=Q(1,10**5)
w=Q(541,1000)
theta=pi+Q(1,1000)
rim=Q(4,25)
h=Q(1,100)
s=Q(1053,1000)
assert s*s>1+2*rim/3 and Q(115,100)**2>1+2*rim
m=Q(6,5)
k=pi*w
slope=2*tau/rim*(2*theta/h)
assert slope<1 and s+2*tau/rim*k*(Q(115,100)+theta)+slope*m<m
mu=2*w*m*m
assert mu*mu+mu<4 and mu<Q(5,4)**2
assert 2*(mu+2+3*Q(5,4))<15
a=tau/4
beta=Q(4,10**13)
L=8*theta/tau
D=(16*pi*theta+240*theta**2)/tau**2
e=beta*(tau+a)*(24/a**2+8*L/a+D)
p=24*beta*tau/a**2
v=Q(32,1000)**2+e+p
K=1260
ideal=Q(741,1000)-2*Q(146,1000)**2-2*Q(775,1000)*Q(475,1000)*Q(146,1000)
r=2*K*(tau*Q(708,1000)+a)
assert 2*r<ideal and ideal-2*K*tau*Q(708,1000)>Q(573,1000)
tag=(Q(573,1000)-K*a)**2-2*e-3*p
gain=Q(997,1000)*Q(98,100)**3*Q(707,2000)*tag
g=Q(1075,10000)
assert gain>g and 100000*v*v<1
lo=(1-100000*v*v)**2
x=45000*g*g/64
hi=(Q(2,55000)+Q(2,45000))/(3*g/4)**2+4/sum(x**j/factorial(j) for j in range(21))
print("curvature and port upper ppb",e*10**9//1+1,p*10**9//1+1)
print("gain lower ppm",gain*10**6//1,"risk lower and upper ppm",lo*10**6//1,hi*10**6//1+1)
print("ratio above",lo//hi,"carrier",1/(4*beta))
assert lo>51*hi and 4*beta*pi**2/(3*a*a)<1
assert beta*10**20==40000000
