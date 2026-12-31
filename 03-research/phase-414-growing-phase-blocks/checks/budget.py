from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
S=231
eps=24*(F(22,7)**2/32)**9+F(22,7)/9000
c=F(2,5)
eta=F('.8')
N=100000
V=2*S*(c+2*eps)
bias=2*eps*up(2*S)
gain=2*eps/c+up((c+2*eps)/N)/c
print('witness bias upper millionths',-(-bias*10**6//1))
for b in (100,200,500,1000,2000,5000,10000,20000,100000):
    assert N%b==0
    q=up(2*V**2/(N*(b-1)))
    rmse=bias+up(4*V/N+q)+gain
    risk=rmse**2/(2*eta**2)
    print('length',b,'groups',N//b,'fixed schedule upper millionths',-(-risk*10**6//1))
