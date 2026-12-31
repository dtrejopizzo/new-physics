"""Rational bounds using 3.14159 < pi < 3.14160."""
from fractions import Fraction as F
from math import factorial as fac, isqrt
lo,hi=F(314159,100000),F(314160,100000)
def atan(x,n):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
assert lo<16*atan(F(1,5),8)-4*atan(F(1,239),3)
assert hi>16*atan(F(1,5),9)-4*atan(F(1,239),2)
a,delta=F(3,4),F(1,500)
root=F(14143,10000)
norm=F(10014,10000)
assert root**2>2 and norm**2*(1-4*delta/3)>1
J=sum((-1)**(j+1)*(2*hi)**(2*j)/(2*j*fac(2*j)) for j in range(1,14))
r=F(96,100)*norm*(root*J/(2*lo**2)+F(3,2)*root*delta)
P=F(4992,10000)+2*r*r
v=2*r/P
be=norm**2*a*(1-lo**2*a*a/36+hi**4*a**4/1800)
z=a/2
bo=4*(z**3/3-hi**2*z**5/15)
h=(3*(be-bo)+F(1,100))/2
c=1-h*h/2+h**4/24-h**6/720
print("upper r,P,v",*(int(i*1000000)+1 for i in (r,P,v)),"lower c",int(c*1000000),"millionths")
L=F(77,100)
def sqrtlo(x):
    return F(isqrt(int(x*10**18)),10**9)
m=sum(sqrtlo((1+d*F(74,100)*v*(1-L))**2-L*L*v*v) for d in (-1,1))/2
A=(1-c*c)*(1-m)**2
B=(1-L)**2*v*v*(1-c*c)**2/(1-c*c*v*v)
K=100000*P*max(A,B)/142
print("KL upper millionths",int(K*10**6)+1)
assert K<F(449,100)
assert F(1,72)<F(12,100)**2
Kfull=K*F(71,72)/F(88,100)
assert Kfull<F(41,10)
assert sum(F(9,2)**j/fac(j) for j in range(20))+2*F(9,2)**20/fac(20)<99
assert Kfull*F(107,100)<F(98,100)*F(9,2)
assert F(111264,1000000)*(F(46,100)-F(31,1000))-F(31,2000)>F(32,1000)
N=1000000000
C=F(1,2)/F(3,100)+2
assert N*F(32,1000)**2/(8*72*C**2)>5
assert sum(F(5)**j/fac(j) for j in range(10))>100
print("all signal POVMs KL upper millionths",int(Kfull*10**6)+1)
print("excluded shots",107000,"sufficient shots",N)
