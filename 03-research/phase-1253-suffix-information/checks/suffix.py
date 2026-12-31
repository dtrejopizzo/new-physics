from fractions import Fraction as F
def atan(x,n):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
x=(16*atan(F(1,5),12)-4*atan(F(1,239),13))/1392
y=(16*atan(F(1,5),13)-4*atan(F(1,239),12))/1392
rl=x*x-x**4/12
ru=y*y-y**4/12+y**6/360
p=F(4,5)
from math import isqrt
def lower(k,w):
    z=k*p
    root=F(isqrt(z.numerator*10**16//z.denominator)+1,10**8)
    c=1-ru/2
    return rl+max(0,c-w*F(2,1392))**2/(z+2*w*root+w*w+1+2*w)
target=F(176,10**7)
for k in (0,50000,90000,98000,99000):
    w=next(i for i in range(700) if lower(k,i)<target)
    print(k,'necessary width at least',w)
print('Last excluded qubit cut',max(k for k in range(98000,100000) if lower(k,1)>target))
k=99947
a=1/((k+1)*p)
b=a/((k+2)*p)
c=b/((k+3)*p)
base=ru+(1-ru/2)*(a+F(3,4)*(b+3*c)+90*c)
v=(1-ru/2)*(1-1/(54*p))/(k*p+4)
t=v/2
risk=base-v*v/(1+t*t)
print('One-cut upper in trillionths',int(risk*10**12)+1)
assert risk<target
