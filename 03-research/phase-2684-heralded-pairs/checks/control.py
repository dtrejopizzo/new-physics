from fractions import Fraction as F
b,g,q=F(1,10),F(995,1000),F(16,25)
d=F(1,25000)
eps=F(121,10**6)
assert 3*d/(1-d)<eps
c=F(9999,10000)
assert q-eps/2>q*c
err=lambda r:(1+r)*eps/(q*c)
assert err(b)<F(21,100000) and err(1)<F(4,10000)
assert 3+err(1)**2<F(3001,1000)
assert 3+err(1)**2-(g*F(99,100)-err(1))**2<F(204,100)
def V(m,v):
    return v*(1/((m+1)*c)+6/((m+1)*(m+2)*c*c*q))+F(1,10**12)
Y=V(92000,F(3001,1000))
Z=V(8000,F(204,100))
r=F(192,10000)
assert Z+F(104,10000)**2<r*r
U=(Y+(b*r+F(21,100000))**2)/g**2
L=4/(F(100000)/(1-b*b)+2400/q)
assert U/L<F(984,1000)
assert U<F(3754,10**8) and L>F(3818,10**8)
assert 8001*F(1,2)**7999<F(1,10**12)
for k in range(2,92001):
    assert (k+1)*(k+2)<=2*(k//2)*(k+8)
print('91999 count inequalities; scaled paired risk < 0.00003754')
print('scaled separate lower > 0.00003818; ratio < 0.984')
