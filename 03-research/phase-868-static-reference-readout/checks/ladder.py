from fractions import Fraction as F
from math import factorial
def atan(n):
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(24))
p=16*atan(5)-4*atan(239)
eps=F(20,5**49)
def series(x,odd):
    return sum((-1)**j*x**(2*j)/factorial(2*j+odd) for j in range(5))
def bracket(n,odd):
    y=(p+eps)/n
    return series(y,odd)-y**10/factorial(10+odd),series((p-eps)/n,odd)
c,C=bracket(6145,0)
margin=F(4,10**7)
for M in (500,501,502):
    v,V=bracket(M+1,0)
    low=100000*(1-C*V**2)-margin
    high=100000*(1-(c*v)**2)+margin
    assert 0<v<V<1
    print(M,'scaled lower and upper in millionths',int(low*10**6),(high*10**6).__ceil__())
    if M==500: assert low>F('3.94')
    if M==501: assert 100000*(1-(C*V)**2)-margin>F("3.94253")
    if M==501: assert low<F('3.94')<high
    if M==502: assert high<F('3.94')
