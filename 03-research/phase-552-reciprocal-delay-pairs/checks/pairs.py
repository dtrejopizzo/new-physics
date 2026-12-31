from fractions import Fraction as F
from collections import Counter
# Coefficients of U^t J U, row-major indeterminates 0..3.
def mon(i,j):
    return tuple(sorted((i,j)))
for i in range(2):
    for j in range(2):
        p=Counter([mon(i,2+j)])
        p[mon(2+i,j)]-=1
        expected={(0,3):j-i,(1,2):i-j}
        assert all(p[k]==expected.get(k,0) for k in p.keys()|expected.keys())
n=4*749999
print('router depth, total signal depth, live width, external inputs',2*n,2*n+50000,257*2,513*2)
assert 2*n*30*F(22,7)*(1+F(2,10**7))+50000*20*F(22,7)<600000000
assert 2911+4*n*F(7,10**15)*10**9<3000
print('mismatch ppb',4*n*F(7,10**15)*10**9)
