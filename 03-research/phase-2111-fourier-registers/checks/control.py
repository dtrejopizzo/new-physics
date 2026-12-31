from fractions import Fraction as Q
from math import factorial,isqrt
n=88752
L=Q(1000001,1000000)
r=Q(56235,10**6)
assert r**4*100000>1
assert n*L*r<4992
assert 3200**2>2*57*(n*L*L+108)
def expfloor(x):
    return sum(Q(x)**i/factorial(i) for i in range(200))
assert expfloor(57)>10**24*5
# omitted discrete momentum weight, ratio after the first omitted mode
alpha=200*(Q(6,16384))**2
assert alpha*2048**2>112 and alpha*4096>Q(1,10)
assert expfloor(112)>10**48
assert 22*10**0<10**2
assert (Q(30*2*8192,n)+r)**2<32
# 26*k^2 tiles, each tail amplitude <= 2*10^(-12*k)
z=Q(1,10**12)
assert 52*z*(1+z)/(1-z)**3<6*z*10
for base,var,tv,target in [(206641,1,Q(3,10**5),14410),(181574,8,Q(1,10000),13640)]:
    mse=Q(base,10**9)+Q(2700*var,n*n)+Q(1,10**8)+4*r*r*tv
    assert mse<Q(target,10**6)**2
    print('variance',var,'step rms millionths',isqrt(int(Q(var,n)*10**12)),
          'tv',tv,'rms upper millionths',isqrt(int(mse*10**12))+1,'threshold',target)
