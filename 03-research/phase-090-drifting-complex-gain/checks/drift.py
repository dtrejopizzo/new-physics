"""Outward bounds for the concealed assignment and complex gain calculation."""
from fractions import Fraction as F
from math import factorial
N,m,n=100000,6000,44000
assert N==2*(m+n)
s,c=F(3,5),F(1,2)
f,fr=F(N,N-1),F(2*n,2*n-1)
a,b=F(18258,10**6),F(1168,10**6)
assert 2*f/m<a*a and F(2*m,2*n*(N-1))<b*b
assert m*(s-c)**2/4 == 15
assert sum(F(15**i,factorial(i)) for i in range(31))>3000000
risk=2*fr/n*(1/s**2+3*f/(m*c**4))+(a+b)**2/(72*c*c)+F(4,72*3000000)
passive=4/(N*F(384236,1594043)+2880)
print("paired upper",risk)
print("passive lower",passive)
assert risk<F(148,10**6)<passive
