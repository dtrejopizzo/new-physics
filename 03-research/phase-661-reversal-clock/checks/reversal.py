from fractions import Fraction as F
from math import factorial
def series(x,p,n):
    return sum((-1)**j*x**(2*j+p)/factorial(2*j+p) for j in range(n+1))
def clock(w,pi):
    return F('4.05')+3*pi/4+2*w
lo,hi=map(F,('3.14159','3.14160'))
for w,n,pi in [(F('.769'),7,lo),(F('.770'),8,hi)]:
    bound=4*clock(w,pi)*series(2*w,0,n)-series(2*w,1,n-1)
    assert (bound>0 if n==7 else bound<0)
print('optimal pointer angle in (0.769,0.770)')
w=F('.769')
assert F('.96')*F('.945')>F('.9')
assert hi*7+F(343,2)<194
g=F('.9')**2*series(2*w,1,7)**2*series(F('.1'),0,3)/4
assert g>F('.20')
risk=(F(15,700)+F(3,2000))/(4*F('.20')**2)
assert risk<F('.144')
assert clock(w,hi)*12500<100000
print('gain > 1/5, risk <=',risk,'time <=',12500*clock(w,hi))
