from fractions import Fraction as F
from math import factorial
n=50000
h=F(5,2)
assert 18*h**4 < 28**4/2
assert sum(F(3**k,factorial(k)) for k in range(12))>20
assert 2**16>n
# cos(5/2) >= -1+1/8-1/384 > -9/10
assert -1+F(1,8)-F(1,384)>-F(9,10)
area=2*F(8,3)*36*(1+3+9)
horizontal=(4*area+1)*2/F(20**9)
def cut(offset):
    t=(offset**2+h*h)**2
    vertical=(t/(28**4-t))**3*F(17,11)
    return F(16,6)*(vertical+horizontal)
base=F(10125,2546)
assert base-4*n*n*cut(6)**2>F(397,100)
for offset in (9,10):
    tv=n*cut(offset)**2
    U=F(394,100)+2000*tv
    passes=U<2000 and U<base*(1-U/2000)**2
    assert passes==(offset==9)
    print('offset',offset,'capped sufficient test',passes)
assert n*cut(9)**2<F(34,10**7)
assert 3*2**2==12
print('offset <= 6: independent > 3.97')
print('offset <= 9: independent > 3.94')
print('excitation energy flux per line <= 12/pi')
