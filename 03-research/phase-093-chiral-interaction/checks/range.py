"""Outward checks for the conditional interaction, aperture and event powers."""
from fractions import Fraction as F
from math import factorial
tau=F(32,243*48**3)
eps=F(16,1000**2)
e,r=F(4,5),F(1,2)
d=e*eps/(1-eps)
bound=F(1,10000)
gap=bound-4*d-3*tau/2
assert gap>0 and gap*gap>128*tau*d
def lowerexp(x):
    return sum(x**j/factorial(j) for j in range(30))
a,b=F(-1,10),F(2,3)
def j(x,y):
    return e**2*(x*y-r)**2/((1+x*x)*(1+y*y)*(1+r*r))
p=j(a,a)-bound
q=e*(a*a+r*r)/((1+a*a)*(1+r*r))-j(a,b)+bound
w=j(b,b)+bound
L=F(1,100)
h=L*(p/(1+L/F(9,25))-2*q/(1-L/F(6,25))-w/(1-L/F(4,25)))
assert h>0 and 25/lowerexp(90000*h)<F(34,1000)
z=F(72,125)-bound-F(538,1000)
assert z>0 and lowerexp(20000*z*z/F(3,2)**2)>100000
print("one minus mean interaction bound",tau)
print("event error below",bound)
print("joint success above",1-F(34,1000)-F(1,100000))
