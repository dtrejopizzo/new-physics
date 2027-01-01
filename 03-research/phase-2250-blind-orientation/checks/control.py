from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(110))
def root(x):
    from math import isqrt
    return F(1+isqrt(int(x*10**24)),10**12)
def ceil(x):return -(-x.numerator//x.denominator)
def short(mu,k):
    assert k<mu
    return tail((mu-k)**2/(2*mu))
q=F(17,20)
v,V=F(89,100),F(91,100)
b=F(689,1000)
assert b*b<v*v*F(3,5) and V*V*F(3,5)<F(706,1000)**2
k=1538
n=1100
g0=F(707,1000)
# orientation error radii
def outside(x):
    u=k*x*x
    return 3*u*tail(u/2)
A=F(14,100)
H=F(20,100)
err=F(1,2000)
shift=V*err*(1+V/(b-H-V*err))
def ming(t):
    return v*(F(7745,10000)*(1-F(52,100)*(t/b)**2)-F(633,1000)*t/b)-shift
def moments(g):
    z=1/(n*g*g)
    return (z*(1+30*z),10*z*z,70*z**3)
def bias(E,g):
    m2,m4,m6=moments(g)
    return E*m2+root(E)*m4/3+m6/36
D=F(2,k)/b**2+8/(k*k*b**3)+6*(2+F(4,k))/(k*k*b**4)
D4=(15+F(12,k))/(k*k*b**4)
E=(V**2*F(1,5)*D+(g0-b+F(706,1000)*F(52,100)*root(D4))**2)/g0**2
E=(root(E)+shift/g0)**2
assert ming(H)>F(47,100)
m=85000*q/3
bad=short(6000*q,3*k)+short(9000*q/3,2*n)+short(m,1)+outside(H)+4*(tail(n*ming(A)**2/16)+outside(A)*tail(n*ming(H)**2/16))
upper=(1/m+3/m**2)/g0**2+bias(E,ming(A))+outside(A)*bias(F(1,4),ming(H))+4*bad
lower=1/(1+100000*q*V*V*(root(F(7,15))+err)**2/3)
assert H/b<F(3,10) and 1-F(52,100)*(H/b)**2>0
assert (1-F(52,100)*(H/b)**2)**2<=1-(H/b)**2
assert F(7745,10000)**2<F(3,5) and F(633,1000)**2>F(2,5)
assert F(22,21)**4*(8+F(8,n))<10
assert F(22,21)**6*(2*(15+F(100,n)+F(16,n*n))+6*(3+F(4,n)))<70
assert V<g0*F(3,2) and ming(H)>g0/2
print('combined exceptions ceiling ppt',ceil(bad*10**12))
print('risk upper and lower units 1e-10',ceil(upper*10**10),int(lower*10**10))
print('relative savings floor ppm',int((1-upper/lower)*10**6))
assert upper<lower
