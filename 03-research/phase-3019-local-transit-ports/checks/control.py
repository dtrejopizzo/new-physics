from fractions import Fraction as F
from math import factorial
pi=F(22,7)
a=F(2,10**10)
beta=F(1,10**20)
tau=F(1,10**5)
D=tau
e=F(7,10**5)
L=80*(pi+F(1,1000))/tau
p=24*beta*D/a**2
v=F(32,1000)**2+e+p
g=F(107,1000)
transfer=F(573,1000)**2-L*a-2*e-3*p
actual=F(997,1000)*F(98,100)**3*F(707,2000)*transfer
print('transfer lower ppm',actual*10**6//1,'p',p,'v',v)
assert actual>g
N=100000
assert N*v*v<1
low=(1-N*v*v)**2
x=45000*g*g/64
high=(F(2,55000)+F(2,45000))/(3*g/4)**2+4/sum(x**j/factorial(j) for j in range(21))
print('risk lower ppm',low*10**6//1,'upper ppm',high*10**6//1+1,'ratio above',low//high)
assert low>51*high
assert pi/D<315000 and (pi/D)**2<10**11
assert D/a==50000
