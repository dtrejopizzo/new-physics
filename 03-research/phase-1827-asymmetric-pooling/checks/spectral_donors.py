"""Exact regression for the symmetric spectral window."""
from fractions import Fraction as F
def w(x):
    return 25*x/(43+82*x)
def ceiling(u):
    return (1-5*u)/(1-3*u)
for j in range(51):
    a=F(j,100)
    s=a*(1-a)
    u=(w(a)+w(1-a))/2
    assert u==(1075+4100*s)/(2*(5375+6724*s))
    assert (ceiling(u)<=F(5,9))==(34604*s>=5375)
    if j in (19,20):
        print(a, u, ceiling(u))
a=F(1,5)
b=1-a
v=(w(a)+w(b))/2
assert ceiling(v)==F(35389,64239)
old=2/(10*(b-F(1,2))**2+2*F(43,25)*a*b)
assert old==F(2500,1813)<F(8,5)
# Rational two-copy dilation with off-site block 2I/5 in the local eigenbasis.
for x in (a,b):
    M=[[x,F(2,5)],[F(2,5),1-x]]
    assert [[sum(M[i][k]*M[k][j] for k in (0,1)) for j in (0,1)] for i in (0,1)]==M
print("paired D",old,"optimized D",4*v/(1-5*v))
