from fractions import Fraction as F
from math import comb
G=4096
assert 90**2<2*G<91**2
assert 2**64 < 12*comb(64,32)
assert 2*12<25 and 2*144*F(22,7)<1000
def drive(p,H,lower,U,S):
    a,b,c=H
    assert 1-p-p*a*a/(2*G)>lower**2
    z=F(b+G*a,90)
    dz=F(c+G*b,90)
    assert z/lower<U
    assert (dz+U*U*a/90)/lower<S
drive(F(1,2),(5,5000,5000000),F(7,10),410,440000)
# tighter source factor sqrt(p/(2G))=1/128
assert F(5000+G*5,128)/F(7,10)<290
assert (F(5000000+G*5000,128)+290**2*F(5,128))/F(7,10)<300000
f=290+91*5
df=300000+290**2+91*5000
assert F(df,G)<210
o=[5+91*F(f,G),5000+91*210,5000000+91*2*df]
assert F(142,100)**2>2
eta=F(1,2**200)
assert 4*F(142,100)*F(1,2**2048)<eta
fac=F(142,100)/(1-eta)
h=[fac*o[0],fac*(o[1]+3*o[0]),fac*(o[2]+6*o[1]+24*o[0])]
for a,b in zip(h,[32,35000,225000000]): assert a<b
drive(F(4,5),(32,35000,225000000),F(31,100),6100,57000000)
assert 8*100000*eta< F(1,10**30)
d=F(4,5)
v=1/(42000*d*F(3,4))
risk=2*(v/F(84,100)+16*F(1,10**8))+2*(v+4*F(1,10**8)+F(10,10**15))**2
assert risk+8*F(1,10**15)<F(95,10**6)
print('linewidth 4096, common hopping 6100, slew 57000000')
print('truncation contribution to risk below 10^-30')
