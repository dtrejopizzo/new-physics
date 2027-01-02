from fractions import Fraction as F
from math import factorial
def upper(x):
    return 1/sum(x**j/factorial(j) for j in range(48))
n=25000
p,x,y,c,h,b=[F(i,1000) for i in (500,300,270,725,26,513)]
assert p<b<c*c and y-c*x>h
assert y*y>p*x*x and y*y<p*F(45,100)**2
def tail(z):
    return upper(n*z*z/(2*(1+c*c)))
false=max(upper(2*n*(c*c-b)**2),tail(h))
miss=upper(2*n*(b-p)**2)+tail(y-c*x-h)
assert max(false,miss)<F(5,1000)
print('false upper ppm',int(false*10**6)+1,'miss upper ppm',int(miss*10**6)+1)
