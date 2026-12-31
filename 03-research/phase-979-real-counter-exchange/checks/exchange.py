"""Rational lower bounds on information, and mean absolute errors."""
from fractions import Fraction as F
l=F(16,25)
s=F(7,66)
D=2*l*l*s
w=1-l/2
N=100000
for design,width,gain in [('single',w,D),('auxiliary',F(1,2),D/2)]:
    info=N*(gain/width)**2
    bound=width/(316*gain)
    assert 316**2<N
    assert info > (1600 if design=='single' else 750)
    assert bound < (F(25,1000) if design=='single' else F(37,1000))
    print(design,'information >=',info,'error <=',bound)
# Normalized time x in [0,1] of a single half pulse.
# Lower cumulative energy via lower Riemann sums.
from math import factorial
pi_lo=F(314159,100000)
pi_hi=F(314160,100000)
assert F(207,100)**2>F(64,15)
def sine(x):
    y=min(x,1-x)*pi_lo
    return sum((-1)**k*y**(2*k+1)/factorial(2*k+1) for k in range(6))
energy=F(1,5)
for i in range(200):
    x=F(i,200)
    y=F(i+1,200)
    lo=min(sine(x),sine(y))
    hi=min(1,max(sine(x),sine(y))+F(17,1000))
    W=F(207,100)*hi**2
    R=F(1)
    while R*R*energy<1:
        R+=F(1,100)
    B=14*R+W**3*R**3/2
    H=164*R+21*W**2*R**3+F(3,4)*W**5*R**5
    assert W*R+B/100<4 and B+H/100<60, i
    energy+=F(64,15)*lo**4/400
print('single-row inverse caps OK')
