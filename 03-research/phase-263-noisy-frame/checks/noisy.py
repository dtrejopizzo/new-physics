from fractions import Fraction as F
from math import isqrt
def root(x):
    n=10**12
    a=F(isqrt(x.numerator*n*n//x.denominator),n)
    assert a*a<=x<(a+F(1,n))**2
    return a
m,r,xi,B=map(F,('.51','.24','.98','.15'))
assert 1-(m+xi*(m+2*r))/4+xi*B/2==F('.70345')
h,k,l,x,y=map(F,('2.796','3.425','-.932','.21053','.132'))
assert h*k>l*l
a=h-2*(h*x+l*y)
d=k-2*(l*x+k*y)
U=((h+k)/(h*k-l*l)+h*x*x+k*y*y+2*l*x*y+B*max(0,a/(2*r),d/(r+m),(a+d+2*l)/(r+m)))/2
assert U*m*xi<F('.35712')
y=F('.172')
x=y+F('.04375')
assert (r+m)*y+2*r*(x-y)==B
A,D,C=x*(1-x),y*(1-y),y-x*y
P,Q=F('.999')*F('.471'),F('.999')*F('.039')
z=2*P*Q*root(A*D-C*C)
L=xi*(root(A*P*P+D*Q*Q+z)+root(A*Q*Q+D*P*P+z))
assert L>F('.37950')
assert m+F('.001')*(2-2*m)<F('.511')
for gap in [F('.1845')-F('.35712')/2,F('.37950')/2-F('.1845')]:
    exponent=100000*gap**2/(2*(F('.511')/2+2*gap/3))
    assert exponent>5
assert sum(F(5**i,factorial) for i,factorial in enumerate([1,1,2,6,24,120,720,5040]))>100
print('delta 0.70345; early L < 0.35712; noisy late L > 0.37950')
print('100000 trials, cutoff 0.1845, both tail exponents > 5')
