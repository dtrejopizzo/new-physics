from fractions import Fraction as F
from math import factorial,isqrt
N,P=4,4
a,b=16000,13000
M,m=12200,9900
assert a*(N-1)+b*N==100000
assert 2*(F(4,5)*a-M)**2/a>24 and 2*(F(4,5)*b-m)**2/b>24
short=7/sum(F(24)**i/factorial(i) for i in range(40))
C=F(8,3)
G=5*(N+P)
for bins in [60,120,240]:
    h=F(N+2*P,bins)
    var=C*(F(4*(2*N-1),m)+F(4*G,M)+F(32*G*(N-1),m*M*h))
    rms=F(isqrt(var.numerator*10**12//var.denominator)+1,10**6)
    bound=short+F(1,20)+F(1,400)+F(N,9*P**2)+h/F(10)+rms
    print(bins,int(bound*10**6)+1)
    assert bound<F('.4')
