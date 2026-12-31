from fractions import Fraction as F
from math import factorial
N=4
a,b=60000,10000
M,m=46800,7600
eta=F(4,5)
eps=F(1,400)
assert a+N*b==100000
assert 2*(a*eta*(1-eps)-M)**2/a>30
assert 2*(b*eta-m)**2/b>30
assert 5/sum(F(30)**i/factorial(i) for i in range(36))<F(1,10**10)
def root(q):
    from math import isqrt
    return F(isqrt(q.numerator*10**12//q.denominator)+1,10**6)
for V,k in [(1,530),(10,152)]:
    assert k%2==0 and k<=M
    phase=F(3,k)+F(min(V,2)*(V+min(V,2))*(k+2),4*(M+1))
    fluct=F(8*(2*N-1),m)
    # stochastic and regression squared errors add before Jensen
    bound=F(1,20)+eps+F(N,600)+root(fluct+4*phase)+F(1,10**10)
    print(V,k,int(bound*10**6)+1)
