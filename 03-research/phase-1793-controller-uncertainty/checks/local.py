from fractions import Fraction as F
from math import factorial,isqrt
def atan(q,n):
    return sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n))
def sqrtlo(x):
    return F(isqrt(int(x*10**24)),10**12)
pl=16*atan(5,12)-4*atan(239,5)
pu=16*atan(5,13)-4*atan(239,6)
v=F(1,1000)
l=sum((-v/2)**j/factorial(j) for j in range(6))
h=l+(v/2)**6/factorial(6)
b=(1-l*l)/(pl*pl*l)
bl=(1-h*h)/(pu*pu*h)
lower=(sqrtlo((l+bl)**2/(b+b*b))-1)/2
upper=(sqrtlo(1+pu*pu/v)+F(1,10**12)-1)/2
print('lower and upper in millionths',int(lower*10**6),-int(-upper*10**6//1))
assert upper/lower< F(1001,1000)
B=F(1,10)
d=F(51,10000)
sinlo=lambda x:x-x**3/6
assert sinlo(B*sinlo(2*d))>(1-l*l)/(2*l*l-1)
d=F(48,10000)
r=F(1,200)
var=B*(r+d*d/r)
assert (1-var/2)*(1-(pu*d*d/2)**2/2)>h
energy=pu**2/(4*B)+(r+1/r-2)/4
assert energy<75
print('robust upper in millionths',-int(-energy*10**6//1))
