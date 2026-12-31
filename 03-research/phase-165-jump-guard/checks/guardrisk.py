from fractions import Fraction as F
from math import factorial
def cone(x):
    z=2*F(88,100)*x-x*x
    b=F(928,100)+3*F(1,3)
    assert z<=F(1,9)
    e=4000*z/(2*b)
    return 2/sum(e**j/factorial(j) for j in range(70))
p=cone(F(6,100))
mgf=1+F(7,8)*(F(9,8)*F(2515,10000)-F(15,8)*F(9,40))
bad=3*p+50*mgf**160
assert bad<F(1,10**6)
loss=F(2)*F(1856,100)/4000/F(88,100)
clip=F(36,10000)*F(1,10000)+4*F(1,10**11)
risk=(F(24,48*760)+12*(F(4,100)+loss)/(48*160)+clip)/F(93,100)**2+4*bad
print('slots',2*(4000+50*920),'risk millionths rounded up',-(-risk.numerator*10**6//risk.denominator))
assert risk<F(86,100000)
