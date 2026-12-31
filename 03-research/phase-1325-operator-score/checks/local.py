from fractions import Fraction as F
from itertools import permutations
from math import factorial
from collections import Counter
C=Counter(tuple(sorted(p[:3])) for p in permutations(range(6)))
assert len(C)==20 and set(C.values())=={36}
q=F('.0225')
assert F('.30')<1-q
assert F('.0375')/(1-q)==F(15,391)
assert (1-q-F('.30'))/20>F('.033')
assert (F('1.3')/20+q)*20<F('1.4')**2
e=F('.000001')
assert 2*F('1.4')*e+20*e*e<F('.033')*F('.0001')
N=95040
err=F('.024')+12*F('.004')
gap=F('.15')*F('.90')-F('.075')-F('.15')*(F('.01')+F('.01')+err)-2*e
def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(110))
assert exp_lower(N*gap**2/(2*F('1.8')**2))>(N+1)*10**8
assert exp_lower(87120*((F('.075')-F(15,391))**2/2-F('.0001')))>2**20*10**14
clock=N*(1+2*F('.0135')+F('.00347')+F('.0034')+F('.006')+F('.008'))
assert clock<100000
pi=F(22,7)
area=3*(pi+F('.004'))
assert 2*area/F('.0016')<12000 and 2*pi*area/F('.0016')**2<10**8
print('20 orientations x 36; coherence error',err,'clock',clock)
print('passive < 1e-14; fresh joint error < 1e-8')
