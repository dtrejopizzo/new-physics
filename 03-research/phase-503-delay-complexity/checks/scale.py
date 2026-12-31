from math import factorial
from fractions import Fraction as F
# Expected trace distance, four unit cells, use exact component tests
n=4
m=25000
eta=F(4,5)
pad=200
eps=F(1,400)
assert n*m==100000
assert (2*n-1)*16/(m*eta) <= F(75,1000)**2
assert F(n,1)/(3*pad)<F(7,1000)
assert F(75,1000)+F(7,1000)+F(1,20)+eps<F(135,1000)
# Large-aperture lower example. Trace leakage <= 2(1+log n)/pi^2
n=9999
assert sum(F(10)**i/factorial(i) for i in range(30))>n
eps=F(1,100)
r=245
assert F(2*11,9)/eps<r
k=3800
assert (n-1-2*k)**2>2*n*r+2*n-1
print('mean trace distance < .135 for 4 cells at 100000 copies')
print('10000 cells at 1% leakage: 3800 positive lags insufficient')
assert 4/(sum(F(6)**j/factorial(j) for j in range(30))*F(31,10)*F(14,10)-1)<F(1,400)
