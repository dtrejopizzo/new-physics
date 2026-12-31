from fractions import Fraction as F
n=50000
r=F(1,5)
eta=F(4,5)
b=eta**2/(2-eta)
prior=24/(n*r*r)
# HH rank two with exact cubic term
slopes=[F(4,25),-F(4,25),-F(4,25),F(4,25)]
mass=[F(4,25),F(6,25),F(6,25),F(9,25)]
a=sum(x*x/y for x,y in zip(slopes,mass))
c=abs(sum(x**3/y**2 for x,y in zip(slopes,mass)))
abar=a+c*r/2+a*r*r/(4*(1-r))
three=b*(1+r*r/(4*(1-r*r)))
assert 4/(prior+abar+three)==F(10125,2546)
a0=F(1,5000000)
assert 4*F(1,10**14)*(1/a0**2-1)<=1
penalty=4*n*n*F(16,33)*a0**2
p=eta/2
for t,goal in [(F(1),F(397,100)),(F(99,100),F(4)),(F(9,10),F(43,10))]:
    C=t*(1-p)/(1-p*t)
    risk=4/(prior+abar+three*C)-penalty
    print('transmission cap',t,'trace factor',C,'risk above',goal)
    assert risk>goal
pi=F(22,7)
from math import comb
assert 2**24<9*comb(24,12)
assert (12*pi/128)**24<F(1,10**9)
for j,cap in enumerate((23,5520,23*53000)):
    assert 3*(12*pi)**j*F(16,100)**(12-j)*10**7<cap
    assert 3*(12*pi)**j*3<cap
assert 25*20<23**2 and 132*400+12*pi*pi<53000
v=5520+F(23**3,2)
a=23*53000+F(3,2)*23**2*5520+F(3,4)*23**5
assert 23+v/100<140 and v+a/100<130000
print('source survival 1e-14, command < 140, slew < 130000')
