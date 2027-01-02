from fractions import Fraction as F
from math import factorial
def exp_bounds(x):
    s=sum(x**i/factorial(i) for i in range(11))
    return s,s+x**11/factorial(11)/(1-x/12)
assert exp_bounds(F(2))[0]>F(22,3)
assert exp_bounds(F(3))[0]>16 and exp_bounds(F(3,2))[1]<5
G=F('1.10')
assert G*(1+F(1,64)-F(4,25))<1
m2=G**2*(1+2*F(1,22)**2+F(9,2420)**2)/4
assert m2<F('.31') and G*(1-F(2,22))==1
pi=F(22,7)
assert 2*F(4,25)**2<F(1,16) and pi**2/(700000*F(8,25)**2)<F('.00014')
z=(F(1,512)+F(1,511))*(F(1,2)+F(324,1022))
assert z/(1-z)<F('.0033')
L=F('.00046')
e=96*pi*L*F('.00089')+32*pi*pi*F('.31')*(F('.0033')**2+2*L*L)+64*F('.000005')
assert e<F('.00157')
print('mean square upper',m2,'score upper',e)
