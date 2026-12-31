from fractions import Fraction as F
from math import factorial
def atan(n):
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(24))
p=16*atan(5)-4*atan(239)
eps=F(20,5**49)
def series(x,odd):
    return sum((-1)**j*x**(2*j)/factorial(2*j+odd) for j in range(5))
def bracket(n,odd):
    y=(p+eps)/n
    return series(y,odd)-y**10/factorial(10+odd),series((p-eps)/n,odd)
c,C=bracket(6145,0)
for k in [289,290]:
    a,A=bracket(k,1)
    lo,hi=100000*(1-(C*A)**2),100000*(1-(c*a)**2)
    assert 0<c<C<1 and 0<a<A<1
    assert lo>F('3.94') if k==289 else hi<F('3.94')
    print(k,'scaled risk in millionths',int(lo*10**6),(hi*10**6).__ceil__())
