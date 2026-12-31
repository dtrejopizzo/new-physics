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
three=2*b*(1+r/(2*(1-r)))
for u,w in [(F(3,5),F(3,5)),(1,F(9,20))]:
    bound=4/(prior+u*abar+w*three)
    print('transmission caps',u,w,'scaled risk >=',bound)
    assert bound>F(394,100)
assert a==F(4,9) and b==F(8,15)
