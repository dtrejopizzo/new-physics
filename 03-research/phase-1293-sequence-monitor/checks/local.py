from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
for p,b in [(F(65,100000),F(18,1000)),(F(1,10**7),F(2,10000))]:
    assert b>36*p/5 and (12*F(22,7))**2*3*p<(128**2-1)*(b-36*p/5)**2
p=F(65,100000)
assert (1-p)**10000<F(151,100000)
assert 4*tail(1000*F(86,1000)**2)+F(151,100000)<F(5,1000)
assert 2*86**2<122**2
miss=F(1,1000)+4*tail(9000*(F(95,100)*F(38,100)-F(8,10000))**2/128)
miss+=16*tail(F(17,2))
assert 4370-1002-1004>1760
assert miss<F(1,100)
hits=sum((i-j)%13==0 for i in range(128) for j in range(128))
assert hits==1262 and F(2,1000)*(1-F(hits,128**2))>p
assert 10000+2*(9000+36000)==100000
print('128 paths, 100000 runs, false rejection < .005, design miss < .01')
