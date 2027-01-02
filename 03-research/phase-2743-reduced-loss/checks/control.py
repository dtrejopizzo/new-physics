from fractions import Fraction as F
def parts(u):
    b=1-u/2
    return b*b/2,u**4/(64*b*b)
def ratio(i,D):
    P=12*D/(F(1,4)-D)
    a,c=parts(F(i,1000))
    b,_=parts(F(i+1,1000))
    x=b+c
    return (F(99,100)**4*x*x/(x+F(1,25))-P)/(a-c+P)
for low,err in [(950,481),(855,94)]:
    m=min(ratio(i,F(err,10**6)) for i in range(low,1000))
    print(low,m)
    assert m>(F(106,100) if low==950 else F(101,100))
from math import factorial
assert sum(F(19**i,factorial(i)) for i in range(60))>10**8
assert F(95,100)*F(9,10)==F(855,1000)
assert F(14,10**6)+4*F(1,10)*F(2,10**4)==F(94,10**6)
assert F(14,10**6)+4*F(7,6)*F(1,10**4)<F(481,10**6)
