from fractions import Fraction as F
pi=F(22,7)
for m in (511,512):
    for k in range(m):
        assert F((k+1)*(m-k),4)<=F(513,4)**2
assert F(1,2)-20*pi/1024>F('.438')
assert 512*pi/F('.9')<1789 and 1024*pi/F('.9')**2<3974
r=3*513*pi*F(3,4096)
dec=r+2*pi*F('1.4')*(F(3,8)+F(2,256))
assert r<F('3.55') and 20+4*pi*pi+pi*F(3,4)+dec<70 and 70+dec<78
L=F(12*70,2048*700000)
R=L+F(10*78,2048*700000)
error=8*3*L*R*12*513*pi
assert error<F('.000001')
print('routing score upper',error,'empty intermediate guides',4*1023)
