from fractions import Fraction as F
from math import factorial
N,M=30000,70000
tv=3*16*2*(M+N)*F(1,6)**16
assert tv<F(4,10**6)
assert 12*F(22,7)*(16+2*1504)*F(9,4)+F(27**3,2)<270000
def bound(n,g,w):
    x=2*n*(g/w)**2
    return 1/sum(x**i/factorial(i) for i in range(60))
cal,good,test=F(69,100),F(62,100),F(605,10000)
p=F(4,5)*(2*F(24,25)-1)
badcal=2**15*bound(N,cal-good,F(4))
misscal=bound(N,p-cal,F(4))
miss=bound(M,good/9-test,F(4,3))
false=bound(M,test-F(7,135),F(4,3))
for name,v in [('train',tv),('calibration',badcal),('miss calibration',misscal),('miss test',miss),('false test',false),('false positive',false+tv),('false negative',misscal+badcal+miss+tv)]:
    print(name,-(-10**6*v//1))
    assert v<F(1,100)
