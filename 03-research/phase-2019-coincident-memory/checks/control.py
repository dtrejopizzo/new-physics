from fractions import Fraction as F
pi=F(314,100)
for s,mu in [(7,F(1,100)),(F(1,25),F(3,100))]:
    A=s/(63*pi)
    lower=min(F(1,4)-A-1/pi**2,(F(1,2)-1/pi)**2-A/2-A**2)
    print('spectral margin above target',lower-mu)
    assert lower>mu+F(1,1000)
assert 4+16/pi**2<6
for j,b in [(1,F(72,100)),(2,F(33,100))]:
    assert 2*j*pi/((j*pi)**2-1)<b
b2=4*F(4,25)*F(21,25)*(F(72,100)*F(33,100)/(175*3*pi))**2
tv2=100000*6*b2/(4*F(3,100))
print('TV squared upper',tv2)
assert tv2<F(1,16)
assert F(4*21,625)*F(9,16)>F(27,100)**2
def state(u,v):
    x,y=u*u/2,v*v/2
    z0=-F(1,5)
    z=z0+u*v/2
    p,q=F(1,2)+x,F(1,2)-y
    d=p*q+z*z
    assert d==F(1,4)+(x-y)/2+z0*z0+2*z0*(z-z0)
    return (1-p-q+d,p-d,q-d,d,z,z), (x,y,z)
for i in range(-4,5):
    a,x=state(F(i,30),F(1,10))
    b,y=state(F(1,15),F(i,40))
    l,m,n=[u-v for u,v in zip(x,y)]
    assert sum((u-v)**2 for u,v in zip(a,b))==l*l+m*m+(2+F(16,25))*n*n
print('real contraction identities passed')
assert (1+F(4,25)/pi**2)/101**2<F(1,10000)
assert 4+16/pi**2<F(12,5)**2 and (F(12,5)+F(4,20000))**2<6
print('100 exterior modes per rail sufficient at stress cap')
