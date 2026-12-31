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
for M in (501,502):
    v,V=bracket(M+1,0)
    maxgain=F(1,2)+(2*C*C-1)*(V*V-F(1,2))
    mingain=(c*v)**2
    assert 0<mingain<maxgain<1
    for d in ([0] if M==501 else [0,360,361,362]):
        x=F(d,10**6)
        vl=1-x*x/2
        vu=vl+x**4/24
        low=100000*(1-vu**2*maxgain)-margin
        high=100000*(1-vl**2*mingain)+margin
        print(M,d,int(low*10**6),(high*10**6).__ceil__())
        if M==501: assert low>F('3.94')
        if M==502 and d<=360: assert high<F('3.94')
        if M==502 and d>=361: assert low>F("3.94")
