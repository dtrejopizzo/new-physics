from fractions import Fraction as F
from math import isqrt
scale=10**12
def kernel(i,j,a,b):
    m=(i-j)**2+(a-b)**2
    return F(isqrt(scale**2//m),scale)
duration=F(22,7)/2
for j in range(2,6):
    delta=sum(kernel(i,j,i,j)-kernel(i,j,i,0)-kernel(i,j,0,j)+kernel(i,j,0,0) for i in range(1,j))
    err=F(4*j,scale)
    assert delta-err>F('.55') and delta+err<3
    duration+=F(22,7)*F('1.733')/(delta-err)
    print(j,delta-err,delta+err)
assert duration<30
# Five trapezoids with unit peak envelope
ramp=F('.0005')
error=duration*15*F('.004')**2/2+5*ramp
assert error<F('.01')
def L(q):return 1-(1-q)**6-6*q*(1-q)**5
lo=L(F('.09'))
fi=lo*(1-2*error)**2
risk=2*(2/(50001*lo)+(2*error)**2+F(1,10**9))
assert (1-lo)**250<F(1,10**9)
assert fi>F('.091') and risk<F('.0017')
print('duration upper, norm error, information lower, risk upper',duration,error,fi,risk)
