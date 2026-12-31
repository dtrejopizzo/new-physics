from fractions import Fraction as F
def test(R,leak):
    # 5 rows, .8/.2 noise normalization, 1/(2 pi) < 1/6
    d=4*5*4*leak*R*2*17/F(6*11)
    z=F(1,100)
    q=d/(1-z)
    factor=F(4,34**2)
    if q>=1 or factor*q*q/(1-q)>z:return False
    m=F(1,500)
    if factor*(5+m)*q*q*(2-q)/(1-q)**2 > m*(1-z):return False
    A=F(4*2546,10125)
    assert F(101,100)**2>A and F(3,2)**2>2
    return 4/(A+2*F(101,100)*F(3,2)*m+2*m*m)>F(394,100)
for R,expected in ((32000,True),(40000,True),(60000,False)):
    assert test(R,F(1,10**7))==expected
    print('period 12, matched rows, ratio',R,'sufficient test',expected)
assert F(32,40000)==F(8,10000)
print('late directional score <= 1/500, independent scaled risk > 3.94 under stated conditions')
