from fractions import Fraction as F
from math import comb,factorial
N=50000
a=F(99,100)
R=F(1,8)
tail=F(factorial(16)**2,9*comb(32,16)*33*16**33)+F(1,2**90)
eps=4*N*tail
print("epsilon x1e18",-(-eps*10**18//1))
for t in [F(i,100) for i in (10,15,20,25,30,40,50)]:
    d=t*F(3,2)*R+(1-t)*(1-a)/2
    # inverse state score bound
    I=(2*t*t+16*t**4*R**2)/(F(1,2)-d)**2
    L=2/(N*I+10/R**2)-8*R*R*eps
    for eta in [F(99,100),F(95,100)]:
        U=(1-(1-t)*a*a*eta*eta)/(N*t*t*eta*eta)+8*R*R*eps
        print(t,eta,-(-U*10**9//1),L*10**9//1,(1-U/L)*10**6//1)
t=F(1,5)
eta=F(99,100)
for delta in [F(1,100),F(2,100),F(3,100),F(4,100)]:
    U=(1-(1-t*(1+delta))*a*a*eta*eta)/(N*t*t*eta*eta)+2*R**2*delta**2+8*R*R*eps
    d=t*F(3,2)*R+(1-t)*(1-a)/2
    L=2/(N*(2*t*t+16*t**4*R**2)/(F(1,2)-d)**2+10/R**2)-8*R*R*eps
    print("drift",delta,-(-U*10**9//1),(1-U/L)*10**6//1)
assert 2**32<9*comb(32,16)
for t in (F(1,5),F(1,10)):
    p=(t+(1-t)*a)/2
    m=p*(1-p)+t*t/4-t*F(3,2)*R
    L=2/(N*2*t*t/m+10/R**2)-8*R*R*eps
    for delta in [F(0),F(1,100),F(2,100),F(3,100),F(4,100)]:
        u=t*(1+delta)
        U=(1-(1-u)*a*a*eta*eta+eta*eta*u*u/2)/(N*t*t*eta*eta)+2*R**2*delta**2+8*R*R*eps
        print("one",t,delta,-(-U*10**9//1),L*10**9//1,(1-U/L)*10**6//1)
