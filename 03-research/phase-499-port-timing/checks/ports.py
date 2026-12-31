from fractions import Fraction as F
from math import factorial
A2=1/F('0.0592')
low=F('.96')*F('.9999')
gain=F('.8')*F(986,1014)**2/F('1.061')
assert gain*low*A2*F('.918')>F('10.5')
assert gain*low*A2*F('.998')*50000/2/(3*300**2*10**6)>F(1,10**6)
assert F('1.001')**4/(low**2*F('.918')*F('.998'))<F('1.2')
assert F(34,21)+F(21,34)<F('2.24')
assert F('.18')-F('.18')**3/6>F('.179')
K=512
s=F(68,49999)/F('.028')/110
def risk(x):
    x+=4*j
    shift=F(12*x,28000)
    margin=(1-F(12,K)-shift)*F('.179')-F(1,K)-shift
    assert margin>0
    return (F('2.24')*s+K*s*s)/margin**2
def tail(x):
    z=F(x**3,10**6)
    def upper(t):
        return 1/sum(t**i/factorial(i) for i in range(40))
    return min(1,upper(z)+upper(2*z))
for j in range(5,10):
    r=risk(0)
    for x in range(5,201,5):
        r+=(risk(x)-risk(x-5))*tail(x-5)
    r+=(1-risk(200))*tail(200)
    print(j,int(r*10**6)+1)
    if j==6:
        assert r+200000/sum(F(20)**i/factorial(i) for i in range(50))<F('.1')
    if j==7:
        assert r>F('.1')
# One early outlier per 500000, conditional on detection.
assert F(200000)**2/500000<300**2
assert 100000*F('.7')/500000*(1-F(99999,500000))>F('.1')
