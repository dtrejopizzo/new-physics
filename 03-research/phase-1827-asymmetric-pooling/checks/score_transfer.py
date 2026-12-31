from fractions import Fraction as F
from math import factorial,isqrt
n=50000
v=F(4,3)
fourth=3*v*v+v*F(25,16*n)
assert 800<29**2
assert 4*fourth/3+F(4000,10**8)<F(267,100)**2
# exp(7 X) <= exp(34), tail past 10
u=F(7*5,4*220)
assert 49*v/(2*(1-u/3))<34
assert sum(F(3**i,factorial(i)) for i in range(12))>20
assert F(4,49*20**12)<F(1,10**16)
# zeta(4) upper via 1+1/16+ integral from 2
z4=1+F(1,16)+F(1,24)
def test(P):
    b=F(11,7*P)+F(2,P*(P-1))
    h=F(8,(P-1)**2)
    if 2*h>=1:return False
    t=n*(h*b*b/2+8*z4/F((P-1)**4)/(1-2*h))
    if t>=1:return False
    chi=t/(1-t)
    root=F(isqrt(chi.numerator*10**24//chi.denominator)+1,10**12)
    assert root**2>chi
    excess=F(267,100)*root+(29*root+F(2,10**8))**2
    return 4/(F(4*2546,10125)+2*excess)>F(394,100)
for P,expected in ((12,False),(800,False),(900,True)):
    assert test(P)==expected
    print('period',P,'score transfer sufficient',expected)
print('at 900: scaled independent risk > 3.94')
