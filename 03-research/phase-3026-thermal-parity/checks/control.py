from fractions import Fraction as F
from math import factorial
def expbelow(x):
    return sum(x**j/factorial(j) for j in range(41))
pi=F(22,7)
w=F('.541')
nu=F('.006')
assert 108000>4*pi*(1+w/nu)**2
eta=F('.997')
assert F('.01')>nu/(1-2*nu)
assert 1/expbelow(2*(F('.54')-81*nu))<F('.9')
k=1500
assert 128<2*9*3**2
assert (3*k//2)**2>23*220000
assert 220000<4*3*140**2
tail=nu/(1-nu)*141/expbelow(F(23))
miss=2*w/k+tail
assert miss<F('.00073')
edge=2*w/1000
assert 4*edge<F('.066')**2
D=1/expbelow(F('1.08'))+2*edge
assert D<F('.343')
tag=(1-2*(miss+(1-eta)*w)-F('.066'))*F('.98')
assert tag>F('.91')
G=tag**2*eta**2*F('.98')**2*F('.707')
assert G>F('.55')
g=F('.55')
n,m=27500,22500
upper=(F(2,n)+F(2,m))/(3*g/4)**2+4/expbelow(m*g*g/64)
v=F('.343')**4
lower=4/(24+2*50000*v/(1-v))
print('missing occupation ppm below',miss*10**6//1+1)
print('tag above ppm',tag*10**6//1,'gain above ppm',G*10**6//1)
print('risk signal above ppm',lower*10**6//1,'joint below ppm',upper*10**6//1+1,'ratio above',lower//upper)
assert lower>F('2.94')*upper
