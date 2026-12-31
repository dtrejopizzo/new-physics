from fractions import Fraction as F
K=F(1,10**8)
for i in range(1,257):
    c=K*i/1024
    r=3*c-4*c**3
    k=(r+c)/(1+r)
    l=(r+2*c*c-1)/(1+r)
    assert -1+F(149,100)*k<=l<0
    assert l*l*(1+k/20)<=(1-k)*(1-F(9,10)*k)**2
    assert (25*k*(k+20)+36)/(1-k)<40
    assert (1-k)*F(101,100)**2>=1
assert F(101,100)**2/2<F(72,100)**2
r=F(18,10)-F(81,100)*K
assert 2/r<=F(112,100) and 40/r<=25
a=F(101,100)
b=F(72,100)
den=1-2*a*K-b*5*F(1,10000)
assert (b*F(112,100)+K)/den<=F(82,100)
assert (2+10*b*F(1,10000)+2*a*K)/den<=3
assert a*F(82,100)<=F(85,100)
assert a*(3+F(15,10))<=5
print('threshold grids',256)
print('loss amplitude factor below',F(85,100))
