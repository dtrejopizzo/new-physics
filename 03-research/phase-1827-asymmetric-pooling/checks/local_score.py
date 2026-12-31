from fractions import Fraction as F
from math import factorial,isqrt
n=50000
v=F(4,3)
assert 147<13**2
u=F(5*5,4*220)
assert 25*v/(2*(1-u/3))<17
assert sum(F(3**i,factorial(i)) for i in range(12))>20
e2=F(4,25*20**6)
e4=F(48,625*20**6)
assert e2<F(1,10000)**2 and e4<F(4,100000)**2
assert e2+F(4,100000*100)<F(9,10000)**2
z4=1+F(1,16)+F(1,24)
def root(q):
    r=F(isqrt(q.numerator*10**24//q.denominator)+1,10**12)
    assert r*r>q
    return r
def test(P):
    b=F(11,7*P)+F(2,P*(P-1))
    h=F(8,(P-1)**2)
    def cost(a):
        if 2*h*a*a>=1:return None
        t=n*a**4*(h*b*b/2+8*z4/F((P-1)**4)/(1-2*h*a*a))
        return t/(1-t) if t<1 else None
    chi=cost(1)
    if chi is None or chi>=F(1,10000):return False
    rem=min(cost(a)/a**6 for a in range(1,21) if cost(a)!=None)
    pair=2*v*F(3,2)*4/F((P-1)**2)
    excess=pair+F(3,2)*v*root(rem)+(13*root(chi)+F(1,1000))**2
    return 4/(F(4*2546,10125)+2*excess)>F(394,100)
for P,expected in ((12,False),(450,False),(500,True)):
    assert test(P)==expected
    print('period',P,'sufficient test',expected)
print('period 500: independent scaled risk > 3.94')
