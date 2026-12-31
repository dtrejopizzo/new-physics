from fractions import Fraction as Q
b,s,k=Q(3,5),Q(1,2),Q(1,2)
def above(t):
    rhs=b-t+s*s*k*k*t
    assert rhs>=0
    return (s*s*k*t)**2>rhs*rhs*(1-t*t)
l,h=Q(0),b
for _ in range(32):
    mid=(l+h)/2
    if above(mid):
        h=mid
    else:
        l=mid
assert not above(l) and above(h)
print('optimizer in millionths',l*10**6//1,-((-h*10**6)//1))
def err2(t,g):
    assert t*t+g*g==1
    return ((b-t)**2+s*s*(1-k*g)**2)/4
cal=err2(b,Q(4,5))
trial=err2(Q(28,53),Q(45,53))
assert trial<cal==Q(3,20)**2
print('squared trial and calibrated',trial,cal)
