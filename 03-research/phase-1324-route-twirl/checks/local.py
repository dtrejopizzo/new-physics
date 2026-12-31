from fractions import Fraction as F
from itertools import product
from math import factorial
words=[x for x in product((0,1),repeat=6) if sum(x)==3]
chars={}
for x,y in product(words,repeat=2):
    v=tuple((a-b)%3 for a,b in zip(x,y))
    chars[v]=chars.get(v,0)+1
    if all(v):
        assert sum(all((a-b)%3==d for a,b,d in zip(u,w,v)) for u,w in product(words,repeat=2))==1
assert chars[(0,)*6]==20
D=20
N=95040
s=F('.15')
q=s*s
assert s*s/(1-s/3)<F('.024')
assert (F('.7')-q)/D>F('.033')
assert (F('1.3')/D+q)*D<F('1.4')**2
e=F('.000001')
assert 2*F('1.4')*e+D*e*e<F('.033')*F('.0001')
beta=F('.0375')/(1-q)
assert beta<F('.039') and F('.15')<1-q
def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(120))
z=87120*((F('.075')-beta)**2/2-F('.0001'))
assert exp_lower(z)>2**20*10**14
gap=F('.15')*F('.90')-F('.075')-F('.15')*(F('.01')+F('.01')+F('.015')+F('.024'))-2*e
a=N*gap**2/(2*F('1.8')**2)
assert exp_lower(a)>(N+1)*10**10
pi=F(22,7)
for area,t in [(3*pi,F('.0016')),(3*(pi/2+F('.01')),F('.0008'))]:
    assert 2*area/t<12000 and 2*pi*area/t**2<10**8
clock=N*(1+2*F('.0135')+F('.00347')+F('.0034')+F('.006')+F('.0088'))
assert clock<100000
print('400 word pairs; survival >=',1-q,'passive mean coefficient',beta)
print('clock',clock,'passive tail < 1e-14; fresh joint miss < 1e-10')
