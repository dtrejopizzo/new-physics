from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(101))
def ceil(x):
    return -(-x.numerator//x.denominator)
q=F(17,20)
N,T,n=100000,10000,1150
lo,hi=F(89,100),F(91,100)
r=F(2,1000)
eps=F(5,1000)
a,b=F(83666,100000),F(83667,100000)
assert a*a<F(7,10)<b*b
def bound(x,y,s,t):
    g=lo**2*s*(x-eps)*(1-r*r/2)
    G=hi**2*t*min(1,y+eps)
    g0=(G+g)/2
    e=(G-g)/(G+g)
    K=F(22,21)/g
    D2=K**2*2/n
    D4=K**4*(8+F(8,n))/n**2
    D6=K**6*(2*(15+F(100,n)+F(16,n*n))+6*(3+F(4,n)))/n**3
    m=T*q/3
    assert m>2*n
    M=(N-T)*q/3
    bad=tail((m-2*n)**2/(2*m))+4*tail(n*g*g/16)+tail(M)
    return (1/M+3/M**2)/g0**2+e**2*D2+e*D4/3+D6/36+4*bad
fast=bound(F(1),F(1),F(990,1000),F(995,1000))
slow=bound(a,b,F(96,100),F(98,100))
upper=(fast+2*slow)/3+r*r
assert hi**2*(1+2*F(1,4))/3<F(7,15)
x,y=F(99,100)**2,F(96,100)**2
L=F(135,100)
assert L>=F(7,5)*y
assert L>x and (L-x)*(L-F(3,5)*y)>=F(8,25)*x*y
assert hi**2*(x+y/2)<L
lower=1/(1+N*q*lo**2*L/9)
print('fast slow mean upper and fixed lower in billionths',ceil(fast*10**9),ceil(slow*10**9),ceil(upper*10**9),int(lower*10**9))
print('savings floor ppm',int((1-upper/lower)*10**6))
assert upper<lower
