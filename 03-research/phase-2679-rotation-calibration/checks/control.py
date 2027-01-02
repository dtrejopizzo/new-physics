from fractions import Fraction as F
from itertools import product
b,g,e=F(1,10),F(86,100),F(1,100)
m,n=9100,90900
L=4/(24/b**2+(m+n)/(2*(1-b)))
C=F(4,n)+b*b*(F(4,m)+e*e)
U=C/g**2
assert (1-F(401,10**6))*F(98,100)*F(94,100)**2>g
for x,y in product([F(i,20) for i in range(21)],repeat=2):
    assert (1-(x+y)/2)**2-(1-x)*(1-y)==(x-y)**2/4
    assert g*g*(x-y)**2-(g*g-x*y)**2==(x*x-g*g)*(g*g-y*y)
assert C/F(82,100)**2>L and U<L and U/L<F(97,100)
print('441 identity pairs; U, L, U/L, threshold squared',U,L,U/L,C/L)
assert 3*(F(1,2)-F(2,3)+F(1,4))==F(1,4)
f=lambda r:(1/(1-r)+1/(2+r))/3
L2=4/(24/b**2+(m+n)*(f(F(0))+f(b))/2)
U2=C/F(82,100)**2
assert (1-F(401,10**6))*F(98,100)*F(92,100)**2>F(82,100)
assert L<U2<L2
print('refined four percent U, L, ratio',U2,L2,U2/L2)
