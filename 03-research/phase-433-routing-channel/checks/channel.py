from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
A=F(853,1000)*F(623,1000)
B=F(854,1000)*F(901,1000)
D=A+F(853,1000)*F(900,1000)
L=(2+B-A)**2/D
delay=F(1,10000)
n=1300
mass=F(4,7)
switch=F(4,10000)
def risk(R,k):
    h=R-1-delay
    p=F(314,100)
    lost=2*(1/h+5/(p*F(4,9)*h**2))/(F(4,9)*p*p)
    pre=lost+5*F(22,7)*delay+F(1,1000)
    z=mass*F(16,25)-pre-switch
    mu=4166*z
    assert mu>n and (mu-n)**2/(2*mu)>12
    delta=F(2,100)+L*pre/(mass-pre)
    movement=switch/z+F(9,64)*k
    return (up(F(12))*(L*movement+F(1,2*n))+up(12*delta**2+8*L**2/(4*n)))**2+24/F(27,10)**12
for R in (96,128,192,256):
    for k in (0,20,40,50):
        loss=risk(R,F(k,1000))
        print(R,k,-(-loss*10**6//1))
assert risk(96,F(2,100))<F(1,8)
# Right inverse and variation for a three-symbol noisy reveal channel.
for t in (F(1),F(1,50),F(1,10**6)):
    K=[[t*(i==j)+(1-t)/3 for j in range(3)] for i in range(3)]
    J=[[(F(i==j)-(1-t)/3)/t for j in range(3)] for i in range(3)]
    assert max(sum(map(abs,r)) for r in J)==(4-t)/(3*t)
    assert sum(abs(x-y) for x,y in zip(K[0],K[1]))/2==t
    assert all(sum(K[i][k]*J[k][j] for k in range(3))==(i==j) for i in range(3) for j in range(3))
eps=F(1,4000)
u=F(82,100)*eps/F(122,100)
w=100*(F(81,100)*eps/(F(2,3)-eps)+F(18,100)*u)
assert 7*u+21*w<1
print('positivity cost upper millionths',-(-(7*u+21*w)*10**6//1))
