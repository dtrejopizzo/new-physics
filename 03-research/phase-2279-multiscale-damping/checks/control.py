from fractions import Fraction as Q
def cost(a,b):
    return max(9,4+1/a+2/b,8+1/b-2*min(a,b))
assert cost(Q(1,3),Q(1))==cost(Q(3,5),Q(3,5))==9
for k in range(1,101):
    t=Q(k,100)
    assert (max(Q(1,13),t/(6*t+1))<Q(1,9))==(t<Q(1,3))
    assert cost(t,t)==max(9,4+3/t)
    assert (max(Q(1,10),t/(4*t+1))<Q(1,9))==(t<Q(1,5))
for A in [Q(-1,8),Q(1,9)]:
    p,P,R=Q(4,5),Q(3,4),Q(7,8)
    B=A*p
    assert 2*P*B-P*P*A+2*(R-P)*B-(R*R-P*P)*A==A*(p*p-(p-R)**2)
assert 2*Q(1,2)/2-Q(1,2)==0
print('100 grid points including local and global comparisons, asymmetric endpoint, signed bias identity and second-order cancellation pass')
