from fractions import Fraction as F
from math import factorial
def inverse(x):
    return 1/sum(x**j/factorial(j) for j in range(101))
N=1414
l=F('.501702')
e=F('.955')
R=F('.35')
s=52
noise=F(1,400)
T=1472
B=F('1.82')
t=F(27,100)
assert F('1.46')+2*l*R<B
assert F('.4')+2*l*l*R*R<F('.47')
assert 2*N*l*R<497
logtail=t*(F(T,2)-497)-t*t/2*(N*F('.47')/(1-t*B/3)+s+N*noise)
print('tail exponent floor',int(logtail))
assert 2*inverse(logtail)<F('1.2e-7')**2
assert inverse(t*T)<F(1,10**12)
pi=F('3.14')
x=2*s*(2*pi/T)**2
assert 8*F(22,7)*s<37**2
tail=F(74,T)*inverse(x*128**2)/(1-inverse(x*257))
assert tail<F('1e-7')**2
assert 2*N*l*e>1300
assert 2*F(22,7)*128/T<1
bins=2**26
step=F(T,256*bins)
assert step<F('1e-7')
total=F('.000654')+N*noise/1300**2+4*R*R*(2*(F('1e-7')+3*F('1.2e-7'))+step)+4*R*step*2/1300
print('risk upper in billionths',-(-total*10**9//1))
assert total<F('.000657')
