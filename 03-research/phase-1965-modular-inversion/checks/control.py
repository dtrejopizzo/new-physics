from fractions import Fraction as Q
from itertools import product
def f(t,x):
    return 2*(t**3+x*t*t)/(1-t*t)
t,x=Q(1,5),Q(1,6)
a,y=Q(7,50),Q(1,8)
ft=2*(3*t*t+2*x*t+ t*f(t,x))/(1-t*t)
fx=2*t*t/(1-t*t)
assert x+f(t,x)==Q(71,360)<t
assert ft==Q(347,864) and fx==Q(1,12)
assert (ft+fx)/(1-ft)==Q(419,517)<1
assert y+f(a,y)==Q(66469,490200)<a
assert y+f(a,y)+f(t,x)==Q(122171,735300)<x
count=0
for n in range(1,12,2):
    for word in product((-1,1),repeat=n):
        g=sum(word)
        assert (g%4==1)!=((-g)%4==1)
        for i in range(n+1):
            l=sum(word[:i])
            r=g-l
            assert 2*Q(4)**l*Q(2)**abs(g)/(1+Q(4)**g)<=2*Q(2)**(abs(l)+abs(r))
        count+=1
print("rational margins passed, gamma = 419/517")
print(count,"odd words and all cuts passed at R=4")
