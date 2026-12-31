from fractions import Fraction as F
from math import factorial
def exp_bounds(x):
    n=80
    part=sum(x**j/factorial(j) for j in range(n))
    return part,part+x**n/factorial(n)/(1-x/n)
# Machin formula with alternating series endpoints
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
lo=16*atan(F(1,5),10)-4*atan(F(1,239),11)
hi=16*atan(F(1,5),11)-4*atan(F(1,239),10)
e=F(1,40000)
assert exp_bounds(F(10))[1]<1/e<exp_bounds(F(11))[0]
# a=e/11, log((1+a)/a)<14
a=e/11
assert exp_bounds(F(14))[0]>(1+a)/a
upper=(e+a)*(14+2)/(2*lo)+e*(1+1/(48*lo))
lower=e*(10-1/F(12))/(2*hi)
assert upper<F(1,10000)
print('at 1/40000, lower floor and upper ceiling in billionths',int(lower*10**9),int(upper*10**9)+1)
