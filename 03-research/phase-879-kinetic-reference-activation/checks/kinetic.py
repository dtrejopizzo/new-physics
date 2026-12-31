from fractions import Fraction as F
from math import comb
N=100000
s2=1-F('3.94')/100000
delta=F('0.01')
# N times chord squared at h = 0.1 / sqrt(N)
chord=F(1,100)*(1-F(1,2400*N))**2
test=1-2*delta-8*(1-s2)/(s2*chord)
assert test>F('0.94')
assert (10*test)**2-F(1,16)>F('9.38')**2
print('external standard deviation lower factor > 9.38')
# Hoeffding at a midpoint 3N/16. 2 exp(-N/128) is conservative.
assert 2*(N+1)*F(1,2)**(N//128)<F(1,10**200)
for n in range(2,22,2):
    mass=fail=F(0)
    for j in range(n+1):
        for k in range(n//2+1):
            w=F(comb(n,j)*7**(n-j),8**n)*F(comb(n//2,k),2**(n//2))
            mass+=w
            if j>k: fail+=w
    assert mass==1 and fail<=2*F(1,1+F(n,128))
print('two-bin requests and supply normalized for even N=2..20')
print('N=100000 full TV upper below 10^-200')
