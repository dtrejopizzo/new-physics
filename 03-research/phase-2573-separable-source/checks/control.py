from fractions import Fraction as F
from math import factorial
def contrasts(a,b,c,d):
    return (int(a==b and c==d),int(a==c and d==b))
assert contrasts(0,0,1,1)==(1,0) and contrasts(0,1,0,1)==(0,1)
x,r,p=F(4,100),F(1,5),F(1,2)
assert 2*r+2*r+2*x+F(12,100)==1 and r+x<F(3,10)
n,d=12500,F(1,4)
a=n*d*d*r*r/2
u=4*p/(n*(1-d)**2*r*r)+8/sum(a**j/factorial(j) for j in range(55))
l=1/(1+50000*x*x)
assert u<F(7114,10**6) and u/l<F(577,1000)
assert F(4,10)*F(1,4)/4>r*r/(4*p)
print('upper ppm',int(10**6*u)+1,'lower',l,'ratio upper ppm',int(10**6*u/l)+1)
