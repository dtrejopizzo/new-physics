from fractions import Fraction as F
from math import isqrt
from itertools import combinations
basis=list(combinations(range(1,5),2))
def swap(pair):
    if 1 not in pair:return pair
    return (1,{j:k,k:j}.get(pair[1],pair[1]))
for j in range(2,5):
    k,l=sorted({2,3,4}-{j})
    I,J=(1,j),(k,l)
    h=(-1)**(j-1)*(1 if j==2 else -1j)
    for pair in basis:
        assert swap(swap(pair))==pair
        x=swap(pair)
        if k not in x or j in x:
            assert pair not in (I,J)
            continue
        # scaled W on the ordered single particle indices 1,l
        col=(1,h) if 1 in x else (-h.conjugate(),1)
        incoming=1 if 1 in x else -1
        out={swap((1,k)):incoming*col[0],swap((k,l)):-incoming*col[1]}
        assert out==({I:1,J:-h} if pair==I else {I:h.conjugate(),J:1})
    assert abs(h)==1
f=lambda r:(1/(1-r)+1/(2+r))/3
L=4/(2400+50000*(f(F(0))+f(F(1,10))))
assert L==F(189,2544650)
d=F(1,25000)
assert 3*d/(1-d)<F(121,10**6)
assert (9+F(4,4000))**2<100*(1-d)
for xi,limit in [(F(0),79),(F(2,10000),91)]:
    e=F(121,10**6)+2*xi
    V=F(9,2)+9*e
    x=V/8000+(F(1,100)+3*e)**2
    root=F(1+isqrt(x.numerator*10**24//x.denominator),10**12)
    assert root**2>x
    U=(V/92000+(3*e+root/10)**2)/F(995,1000)**2
    assert U/L<F(limit,100)
    print('error',xi,'ratio upper millionths',-(-(U/L).numerator*10**6//(U/L).denominator))
