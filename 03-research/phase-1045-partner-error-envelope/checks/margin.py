from fractions import Fraction as F
from math import factorial
lo,hi=F(3,4),F(4,5)
A=F(665,1000)
amin=F(636,1000)
assert amin**2<=F(3,4)*lo**2*F(98,100)**2
assert F(956,1000)*A<=amin and (F(1044,1000)*A)**2>=F(3,4)*hi**2
drift=F(15,10000)
n=5000
radius=F(21,100)
assert 2*drift**2<F(22,10000)**2
power=n*amin**2*(radius-F(22,10000))**2/4
assert power>21
assert sum(F(21**j,factorial(j)) for j in range(85))>10**9
fail=F(4,10**9)
assert F(22,100)-F(22,100)**3/6>radius
assert F(44,1000)+F(1044,1000)*F(22,100)**2/6<F(525,10000)
assert hi/(n*amin**2)+2*drift**2<(F(202,10000))**2
b=F(525,10000)*F(202,10000)/(1-radius)+F(1044,1000)*drift
v=hi/(40000*A*A)
risk=2*v+4*b*b+8*fail+8*F(1,10**15)
print('risk upper',risk)
assert risk<F(126,10**6)
assert 2*(2*n+40000)==100000
assert 1-F(126,139)>F(9,100)
print('risk < 126/1000000, improvement > 9 percent')
