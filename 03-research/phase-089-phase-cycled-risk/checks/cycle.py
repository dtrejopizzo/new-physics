"""Rational bounds for phase cycling and finite control."""
from fractions import Fraction as F
from math import factorial
m,n=6000,44000
assert 2*(m+n)==100000
s,c=F(3,5),F(1,2)
assert m*(s-c)**2/2==30
assert sum(F(30**j,factorial(j)) for j in range(31))>10**10
P=F(2,n)*(1/s**2+3/(m*c**4))+F(1,72)*(2/(m*c**2)+F(1,10**10))
q,r=F(4,5),F(3,25)
k=q*q/6
I=k*k*(1/(1-q+k*(1-r))+2/(q/2-k*(1+r))+1/(k*(1-r)))
assert I==F(384236,1594043) and r*r>F(1,72)
L=4/(100000*I+288*10)
assert P<F(146,10**6)<F(148,10**6)<L
eta=F(98,100)
eps=F(16,10000)
v=(q*eta*(1-eps)*F(99,100))**2
assert v>s
D=4*((10+F(2,100))*F(22,7))**2/((1-eta)*(1-eps))
assert D<460**2 and D<210000
assert sum(F(4**j,factorial(j)) for j in range(10))>50
assert (2*460)**2<100**3 and 460+100*10//2==960
assert 16+F(210000,120**2)<31
print("paired upper",P)
print("passive lower",L)
print("effective gain",v)
print("pole / W sufficient",20)
