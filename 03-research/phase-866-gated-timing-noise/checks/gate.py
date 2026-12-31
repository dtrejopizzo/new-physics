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
d=F(1,1000)
v,V=1-d*d/2,1-d*d/2+d**4/24
tail=(10*F(22,7)/(F(1,2)*320))**20
assert tail<F(1,10**12)
for k in (293,294):
    a,A=bracket(k,1)
    lo=100000*(1-(C*V*A)**2-3*tail)
    hi=100000*(1-(c*v*a)**2+tail)
    assert 0<c<C<1 and 0<a<A<1
    assert lo>F('3.94') if k==293 else hi<F('3.94')
    print(k,'scaled minimax in millionths',int(lo*10**6),(hi*10**6).__ceil__())
print('tail in units of 1e-15',(tail*10**15).__ceil__())
target=F('3.94')
for misses in (7,8):
    loss=F(misses,10**8)
    low=100000*loss+(1-loss)*lo
    high=100000*loss+(1-loss)*hi
    assert high<target if misses==7 else low>target
    print('loss x 1e8',misses,'scaled millionths',int(low*10**6),(high*10**6).__ceil__())
