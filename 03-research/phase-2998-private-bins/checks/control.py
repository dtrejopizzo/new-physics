from fractions import Fraction as Q
from math import comb
def cap(n,k,l):
    allsets=comb(n,k)
    one=l*comb(n-l,k-1)
    many=allsets-comb(n-l,k)-one
    return Q(one*min(k,n-k)-many*k,k*allsets)
for n in (8,16):
    b=[max(cap(n,k,l) for l in range(n+1)) for k in range(2,n+1)]
    print(n,'bins: k=2,3',*b[:2],'maximum',max(b))
    if n==16:
        assert max(b[:2])<=Q(3,8) and max(b)<=Q(1,2)
    else:
        assert b[0]>Q(3,8)
assert Q(3,8)+Q(5,8)/64<Q(2,5)
assert Q(71,100)**2>Q(1,2)
assert Q(21,100)**2<Q(1,2)*Q(1,10)
assert 2750*Q(48,1000)**2>6
assert all(cap(16,k,l)<=Q(3,8) for k in range(2,17) for l in range(9,17))
v=Q(46113509,53045000)*Q(98,100)
t=Q(22,100)
assert 2*Q(123,1000)**2<(v*(t-t**3/6))**2
assert Q(99,100)*v*(1-t*t/2)*Q(707,1000)-Q(3,1000)>Q(578,1000)
assert 2750*Q(30,1000)**2>Q(24,10)
print('dense masks checked, .22 angle, mean > .578, miss exponent > 2.4')
