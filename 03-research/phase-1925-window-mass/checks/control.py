from fractions import Fraction as Q
p=Q(1,2)
alpha=Q(1,4)
assert p/2==alpha and p+(1-p)/2<1
assert 1-p==Q(1,2) and 1-alpha==Q(3,4)
for n in (1,10,1000,100000):
    d=10**6*(n+1)**2
    b=Q((n+1)**2,d+n)
    assert b<Q(1,10**6)
    lower=Q(7071,10000)
    assert lower**2<1-p
    print(n,d,'strict trace-distance lower',lower-Q(2,1000)-Q(1,10**6))
