from fractions import Fraction as F
from itertools import product
def avg(v,k):
    return sum(x*v[(i+k)%7] for i,x in enumerate(v))/7
gap=max(abs(avg(v,1)-avg(v,3)) for v in product([F(4,5),F(1)],repeat=7))
print('gap',gap)
A=F(853,1000)*F(623,1000)
B=F(854,1000)*F(901,1000)
D=A+F(853,1000)*F(900,1000)
L=(2+B-A)**2/D
assert 2*(B-A)*(2+B-A)**3/D**2<4
print('L',-(-L*10000//1))
delay=F(1,10000)
err=5*F(22,7)*delay+F(1,1000)
for R in (48,64,96,128,160,192,256,512):
    h=R-1-delay
    p=F(314,100)
    lost=2*(1/h+5/(p*F(4,9)*h*h))/(F(4,9)*p*p)
    z=F(4,7)*F(16,25)-err-lost
    mu=4166*z
    n=1250
    assert mu>n and (mu-n)**2/(2*mu)>12
    bias=F(2,100)+F(1,2*n)+L*(gap/(4*F(16,25))+(err+lost)/z)
    risk=12*(L**2/(4*n)+bias**2+1/F(27,10)**12)
    print(R,-(-bias*10**6//1),-(-risk*10**6//1))
    if R>=256: assert risk<F(1,8)
assert gap==F(2,175)
# Polynomial bounds for correlated gain construction.
eps=F(1,4000)
u=F(82,100)*eps/F(122,100)
w=(F(81,100)*eps/(F(2,3)-eps)+F(18,100)*u)*100
assert 7*u+21*w<1
print('Walsh perturbation upper millionths',-(-(7*u+21*w)*10**6//1))
