from fractions import Fraction as F
N=40000
R=F(3,20)
lower=9/(1/(1-R**2)+42/(N*R**2))
print('scaled lower millionths',int(lower*10**6))
for e in (F(9,10),F(19,20),F(49,50),F(1)):
    q=e*F(99,100)
    r=e/(2-e)
    assert (1-e)*r-e==-r
    m=q*q+2*q*(1-q)/3
    second=(2/r**2+1)*m+q*q*R**2/r**2
    upper=2*second/m**2
    # Conditional TV per pair. Martingale variance and worst drift.
    eps=F(1,10000)
    A=2/(r*m)
    rms=__import__('math').isqrt(int((upper+8*A*A*eps)*10**24))+1
    stressed=F(rms,10**12)+200*2*A*eps
    assert 200**2==N
    print('capture',e,'scaled upper millionths',int(upper*10**6)+1,'saving ppm floor',
          ((1-upper/lower)*10**6)//1,'stressed ppm floor',((1-stressed**2/lower)*10**6)//1)
