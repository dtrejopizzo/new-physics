from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(60))
n=82000
for p,b in [(F(5,4)*F(70,n),F(25,1000)),(F(1,10**7),F(2,10000))]:
    assert b>36*p/5 and (12*F(22,7))**2*3*p<(128**2-1)*(b-36*p/5)**2
B=F(20,3)
assert tail(F(7))+4*tail(n*F(9,100)**2/(2*B**2))<F(4,1000)
assert 2*90**2<128**2 and 2*180**2<255**2
miss=F(82,100000)+4*tail(9000*(F(95,100)*F(38,100)-F(8,10000))**2/128)
miss+=16*tail(n*F(85,100)*F(11,100)**2/(2*B**2))
assert miss<F(1,100)
assert 4370-1102-1104>2030
assert n+2*9000==100000
print('100000 runs, transfer factor 5/4, false rejection < .004, design miss < .01')
