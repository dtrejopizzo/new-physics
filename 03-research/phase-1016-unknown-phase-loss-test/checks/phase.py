from fractions import Fraction as F
from math import factorial
r=F(38,100)
q=F(98,100)*F(8,10)
a,b=F(-11,100),F(55,100)
m,n=8500,2600
N=100000-2*m-n
C=2*r/(1+r*r)
V=q*q*C
t=F(47,1000)
bias=F(1,1000)
c=F(985,1000)
assert 2*(t+bias)**2<V**2*(1-c*c)
assert F(1,m)<F(109,10000)**2
assert 2*F(1415,1000)*(F(109,10000)+bias)/V<F(83,1000)
def joint(x,y,w):
    return q*q*((x*y)**2+r*r-2*r*x*y*w)/((1+x*x)*(1+y*y)*(1+r*r))
d=F(1,10000)
p=joint(a,a,1)-d
s=q*(a*a+r*r)/((1+a*a)*(1+r*r))-joint(a,b,c)+d
w=joint(b,b,c)+d
l=F(14,1000)
h=l*(p/(1+l/F(36,100))-2*s/(1-l/F(24,100))-w/(1-l/F(16,100)))
G=(V*c-(1-q)**2)/2-bias
z=F(85,1000)
assert G>2*z
def expgt(x,v):
    assert sum(x**j/factorial(j) for j in range(48))>v
expgt(m*t*t/2,11000)
expgt(n*z*z/2,11000)
expgt(N*h,2400)
assert F(5,11000)+F(50,2400)<F(22,1000)
print("pilot, Gaussian, local",2*m,n,N)
print("Gaussian mean lower",G,"Bell reciprocal contraction",h)
print("union null rejection <= 1/50, miss below 22/1000, mean chord error below 83/1000")
