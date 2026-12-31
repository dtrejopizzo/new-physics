from fractions import Fraction as F
from math import comb,factorial
m=16
moment=F(sum(comb(m,j)**2*(m-2*j)**(2*m) for j in range(m+1)),comb(2*m,m))
tail=moment*(F('6.3')/180)**(2*m)
assert tail<F(1,10**15)
assert 3*180/3<14**2*(1-3*tail)**2
q=F(2,3)*F('.21')**2
assert comb(33,17)*q**17<F(1,10**16)
assert 132*F('6.3')/5400<F('.155')
g=F('.00000009')
h=F('.003')
n=26
err=14*(1980*h)**n/factorial(n)
assert n*n/h<475**2
assert 475*475*h*err**2<g
assert 14**2*tail*(F('.25')/F('.247'))**(2*m)<g
assert 14**2*(5580+4)**2<g*(270000000)**2
assert 270000000+476**3//2<330000000
print('three paths; delay stages <= 132; added delay < .155 T')
print('half-width 180; maximum 5580; peak < 476; slew < 330000000')
assert 2*F(50)**5/factorial(5)*F(10,7)**6<F(5*10**7)
assert 2*(F('.041')-F('.041')**3/6)>F('.08')
print('uniform dark bands require forward polynomial degree >= 12')
