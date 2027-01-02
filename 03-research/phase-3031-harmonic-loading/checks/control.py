from fractions import Fraction as F
from math import factorial
pi=F(22,7)
e=F(1602176634,10**28)
u=e*10**15
time=10*2*pi*e/(F(662607015,10**42)*10**12)
def expbelow(x):
    return sum(x**i/factorial(i) for i in range(13))
base=(24*64+2*27500*64/F(63))/100000
assert base<F('.758')**2
for spacing in (0,2,4):
    M=F(6)
    if spacing:
        q=1/expbelow(F('3.14')*spacing/4)
        M=1+4*q/(1-q*q)
    k=F('.2')/M
    area=u/k
    loss=time*F('.541')/153*area
    short=6*F('.97')*153*F('.00049')/area
    print('spacing',spacing,'kappa above micro',k*10**6//1,'shortfall above',short//1,'loss ppm below',loss*10**6//1+1,'concentration necessary above milli',F('.242')*1000//loss)
    if spacing:
        assert k>F('.1') and short>270
        assert 1-2*loss>0
        ratio=base/(1-2*loss)**2
        print('risk ratio below ppm',ratio*10**6//1+1)
        assert ratio<1
    else:
        assert short>89 and 12*153*k>60
