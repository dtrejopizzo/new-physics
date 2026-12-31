from fractions import Fraction as F
from math import comb,factorial
N=50000
a=F(99,100)
R=F(1,8)
tail=F(factorial(16)**2,9*comb(32,16)*33*16**33)+F(1,2**90)
eps=4*N*tail
print("thermal TV upper x1e20",-(-2*eps*10**20//1))
for u in (F(0),F(1,2),a,F(1)):
    for eta in (F(0),F(95,100),F(99,100),F(1)):
        for w in (F(0),F(1,2),F(1)):
            click=eta*u*(1-w)
            route=w/(1-click) if click<1 else 0
            assert 0<=route<=1
            assert (1-click)*route*u==u*w
            assert (1-click)*(1-route*u)==1-u*w-click
t=F(1,5)
eta=a
vac=1/(N*eta*t)
p=(t+(1-t)*a)/2
var=2*eta*p*(1-eta*p)+eta*a*(1-eta*a/2)-eta**2*(1-t)*a*a+eta**2*t*t/2
# each coordinate averages N/2 bounded reports
m=N//2
fourth=(4*var/m**3+3*(m-1)*var**2/m**3)/(2*eta*t)**4
old=var/(N*eta**2*t*t)-2*fourth/R**2-8*R**2*eps
new=vac+8*R**2*eps
assert old>new
print("fixed raw decoder lower, empty upper x1e9",old*10**9//1,-(-new*10**9//1))
# midpoint second difference: sqrt(1-t) for t=.19,.20,.21
from math import isqrt
def low(x):return F(isqrt(x*10**24//1),10**12)
gap=eta*a*(2*low(F(80,100))-low(F(81,100))-low(F(79,100))-F(2,10**12))/8
print("one-copy coherent TV floor x1e12",(gap-2*eps)*10**12//1)
t=F(1,10)
p=(t+(1-t)*a)/2
var=2*eta*p*(1-eta*p)+eta*a*(1-eta*a/2)-eta**2*(1-t)*a*a+eta**2*t*t/2
fourth=(4*var/m**3+3*(m-1)*var**2/m**3)/(2*eta*t)**4
old=var/(N*eta**2*t*t)-2*fourth/R**2-8*R**2*eps
new=1/(N*eta*t)+8*R**2*eps
assert old>new
print("t=.10 fixed lower, empty upper x1e9",old*10**9//1,-(-new*10**9//1))
