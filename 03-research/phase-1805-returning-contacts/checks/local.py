from fractions import Fraction as F
from math import isqrt,factorial
def up(x):
    return -(-x*10**12//1)
def root(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
N=100000
n=N//2
B=4
M=N-B
cap=F(8,5)
m=F(445811,10**9)
x=N*(4*m*m+F(1,2000)**2)
assert 0<x<1
cosine=root(x/(2*(1-x)))
mode=F(24,100)**8/factorial(8)
tv=2*M*cap*mode
change=16*(F(1,N)+F(1,M))
res=(F(1,10**11)+F(1,50)+cap*(F(3,800)*change+mode))**2
h=(F(1,1000)**2/F(499,1000)+res/2)/20
q=F(1,40)
chi=2*M*h*h/(q*(1-q))
assert chi<1
prefix=root(chi/(1-chi))/2
p=2*h
cut=F(145,1000)
rms=16*root(p*p+p/n)/cut+2*root(F(2,10**9))+8*B/(cut*n)
joint=(root(F(7621357,10**9))+rms)**2+4*tv
sep=2-2*cosine-4*(prefix+tv+B*q)
print('calls, grid, returns',N,M,B)
for name,z in [('cosine',cosine),('projection',tv),('prefix TV',prefix),('joint risk',joint)]:
    print(name,'upper trillionths',up(z))
print('separate risk lower trillionths',-up(-sep))
assert joint<F(1,100) and sep>1
