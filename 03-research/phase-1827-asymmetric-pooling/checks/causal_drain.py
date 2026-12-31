from fractions import Fraction as F
from math import factorial,comb
n=50000
# sin(pi/8)>3/8 from sqrt(2)<23/16
assert F(23,16)**2>2
k=32
D=16*n*2*factorial(12)/ (6*k**12*(11*F(3,8))**13)
print('distance',D)
assert 4*n*D<F(1,1000)
assert F(10125,2546)-4*n*D>F(397,100)
loss=F(1,10**7)
eta=F(4,5)
assert eta*(1-loss)>F(7999,10000)
fault=5*eta*loss/(1-eta*(1-loss))
b=F(183,100000)+8*F(1,10000)+6*F(15,100000)
risk=F(393,100)+16*fault+16*(1+b)*fault+n*(16*b*fault+64*fault**2)
assert risk+4*n*D<F(394,100)
assert 2**12<9*comb(12,6)
pi=F(22,7)
assert (6*pi/128)**12<F(1,10**9)
assert 3163**2*loss>1 and pi/20<F(16,100)
for j,cap in enumerate((17,2040,255000)):
    assert 3*(6*pi)**j*F(16,100)**(6-j)*3163<cap
    assert 3*(6*pi)**j*2<cap
assert 13*20<17**2 and 30*400+6*pi*pi<15000
v=2040+F(17**3,2)
a=255000+F(3,2)*17**2*2040+F(3,4)*17**5
assert 17+v/100<63 and v+a/100<28000
assert 32*32*F(3,6)==512
print('source residual',loss,'command < 63, slew < 28000')
print('controlled < 3.94 vs independent > 3.97')
assert risk+128*n*fault**2<F(394,100)
print('undrained controlled < 3.94 by pair covariance')
