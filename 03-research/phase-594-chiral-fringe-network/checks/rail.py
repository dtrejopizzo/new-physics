from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
# positive and negative equicorrelation Gram spectra
for s in (1,-1):
    assert 1+s>=0 and 1-F(s,2)>0
r=F(65,1000)
Q=F(54,100000)
a=F(83,10000)
s=a+Q/(4*a*F(195,100))
assert r<F(255,1000)**2
assert (3+F(260,1000)**2)/16<F(438,1000)**2
cost=F(1733,1000)*(s+F(1,1000))+Q+F(1,10**6)
assert cost<F(32,1000)
gap=F(472,1000)-F(438,1000)-F(32,1000)
assert gap*F(6,16)==F(75,100000)
u=F(2,100)
assert (1-u*u)/2>=F(4998,10000)
miss=tail(15000*(F(3,100)-u*u)**2/2)+tail(70000*F(128,10000)**2/2)
print('ideal miss upper ppm',1+int(miss*10**6))
assert miss<F(5,1000)
