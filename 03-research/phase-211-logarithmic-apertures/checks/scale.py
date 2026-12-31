from fractions import Fraction as F
from math import comb
pi=F(22,7)
L=64
x=2*pi/100
eta=F(99,100)
b=eta*(1-x*x/6)*(F(1,2)-8*pi/L**2)
assert b>F(488,1000)
z=F(512,1000)
assert z*z>F(1,2)-b*b
n=100
vol=sum(comb(n,j) for j in range(11))
delta=F(1,2)-2*b*b
d=(1-n*delta/11-F(1,5))/(vol*z**n)
print('mismatch upper ppm',-(-delta*10**6//1))
print('dimension lower integer',d//1,'bits at least',(d//1).bit_length())
assert d>2**48
