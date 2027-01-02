from fractions import Fraction as F
from math import factorial
for first in (0,1):
    for delta in (-1,1):
        assert (2*first+2*first)%4==0
        assert (2*first-2*delta+2*(1-first))%4==0
s=F(98,100)**2
p=s/2
A=s/(1+s)
b=(1-s)/(1+s)
V=p*(1+A)+2*b*p*p*F(4,5)**2
v=8*V**2
L=4*(1+b)**2+1
n=12500
R=(p*F(78,100)*(1+A))**2*(1-F(4,5)**2/2)
z=n*R**2/(8*(v+L*R/6))
u=v/(n*R**2)+2*L*v/(n*n*R**3)+8*(L**2*v/n**3+3*v**2/n**2)/R**4
u+=4/sum(z**i/factorial(i) for i in range(55))
u+=8*50000*(F(22,7)/(200000-F(3,1000)))**2
print('upper ppm',int(10**6*u)+1,'minimum contrast ppm',int(10**6*R))
assert u<F(889,100000)
