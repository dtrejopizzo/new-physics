from fractions import Fraction as F
from math import isqrt
N=100000
R=100
b=5000
assert R<=256
D=sum(R//j for j in range(1,R+1))-isqrt(R)
leak=F(4,(R+1)**2-1)
ell=F(4,323)
floor=2*ell-ell*ell
print('ordered off-diagonals',D)
print('PPS4 lower millionths',isqrt(floor.numerator*10**12//floor.denominator))
for eta in [F(1),F(1,2),F(1,4)]:
    risk=F(25,(R+1)**2)+(F(D,N-b)+F(1,b))/eta
    upper=isqrt(risk.numerator*10**12//risk.denominator)+1
    print('efficiency',eta,'upper millionths',upper)
for R in [64,72,80,96]:
    D=sum(R//j for j in range(1,R+1))-isqrt(R)
    p=10000
    eta=F(1,4)
    G=F(2,100)
    assert G**2==1/(4*p*eta**2)
    risk=F(25,(R+1)**2)+G**2+(1+G)**2*(F(D,N-b-p)+F(1,b))/eta
    upper=isqrt(risk.numerator*10**12//risk.denominator)+1
    print('blind',R,D,upper)
    if R==64:
        assert D==272 and risk<F(144,1000)**2
        assert upper+149<144000 and F(5,65**2*8)<F(149,10**6)
        assert floor>F(156,1000)**2
        assert 85000+5000+p==N
