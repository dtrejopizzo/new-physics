from fractions import Fraction as F
from math import isqrt
def root(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
s=F(5,2)
x=F(1,256)
M=F(9,2)
raw=[1,M,2*M**2+M,6*M**3+6*M**2+M,24*M**4+36*M**3+14*M**2+M]
assert sum(a*b for a,b in zip(raw,[7**4,4*7**3,6*7**2,28,1]))<64*1200
assert 8*(F(4*24*11**4,256)+1)<45000
m,n,l=24000,76000,76000
p=F(57,4)
q=p*F(33,128)
L2=q/(m*x)
L4=(3*q*q+F(45000,m))/(m*x)**2
v2=p/(m*x)
v4=(3*p*p+F(45000,m))/(m*x)**2
# V normalized by sqrt(x)
w4=(1+v2)**2+4*L2+4*root(L2*v4)+v4
def risk(t,u):
    r=(1+u/4)*F(37,48)
    a2=r*(1+v2)/(n*x)
    a4=(3*r*r+F(1200,n))*w4/(n*x)**2
    b4=u*u*L4
    e4=b4+6*u*r*root(L4*w4)/(n*x)+a4+4*root(root(b4*w4**3))*root(1200*r*x)/(n*x)**2
    prob=min(1,(a2+u*L2)/(a2+u*L2+t),e4/t**2 if t else 1)
    # N(N-1)-10N+12.5
    f2=2*s*s+4*u
    f3=6*s**3+9*s*4*t
    f4=24*s**4+72*s*s*4*u+9*16*u*u
    var=(f4-16*f3+87*f2-150*s+F(625,4)-16*t*t+4*F(8,3)*(s+s*s+4*u+F(1,4))+F(32,9))/(16*l)
    rad=min(root(var),var/t if t else 1)
    h=min(prob,F(1,2))
    return rad+min(4*u*prob+2*root(var*h*(1-h)),4*root(u*prob*(u+root(u*u+var))/2))
a,i=max((risk(F(i,4000),F(i+1,4000)),i) for i in range(4000))
print('peak cell',i,'risk ceiling ppm',a*10**6//1+1)
assert m+n==100000
overflow=10*(m+n)*F(5,6)**221
total=a+4*root(overflow)+overflow
assert total<F(45118,1000000)
print('including cutoff ppm',total*10**6//1+1)
