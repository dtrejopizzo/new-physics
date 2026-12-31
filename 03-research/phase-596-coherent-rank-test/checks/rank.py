from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(65))
n=8000
t=50000
assert 6*n+t==98000
bad=max(tail(t*F(14,10**5)),tail(n*F(4,100)**2/2),tail(n*F(8,100)**2/6))
assert bad+F(2,1000)<F(4,1000)
miss=6*tail(n*F(34,1000)**2/(2*(F(46,100)+2*F(34,1000)/3)))+64*tail(n*F(94,1000)**2/6)
print('bad ceiling ppm',int(10**6*bad)+1,'miss ppm',int(10**6*miss)+1)
r=F(169,1000)
h=F(45,10**5)
assert F(314,100)-F(186,1000)/r>2
assert 2*(1-F(1,6))>F(165,100)
x=F(165,100)**2*r/6
y=4*h/r
assert x>y
assert (x/2-2*h-F(7,1000))**2>x*y and x/2-2*h>F(7,1000)
print('triangle deficit above 0.007')
assert miss<F(4,1000)
