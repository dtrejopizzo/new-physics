from fractions import Fraction as F
from itertools import permutations
from math import factorial
peak=0
for perm in permutations(range(6)):
    a=list(perm)
    count=0
    for step in range(6):
        for j in range(step%2,5,2):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]
                count+=1
    assert a==list(range(6))
    peak=max(count,peak)
assert peak==15
pi=F(22,7)
d=F('.00012')
for area,t in [(3*pi,F('.0016')),(3*(pi/2+d),F('.0008'))]:
    assert 2*area/t<12000 and 2*pi*area/t**2<10**8
N=95040
assert N*(1+2*F('.0135')+F('.00347')+F('.0034')+F('.006')+F('.0064'))<100000
v=15*d*d
e=F('.000001')
b=v/2+e
V=F('.00047')**2
assert (F('.00047')-e)**2>v
assert 2*F('1.15')*b+20*V<F('.00022')*F('.7')/20
def exp_lower(x):
    return sum(x**i/factorial(i) for i in range(120))
z=N*11//12*((F('.075')-F('.0375'))**2/2-F('.00022'))
assert exp_lower(z)>2**20*10**12
gap=F('.15')*F('.85')-F('.075')-F('.15')*(F('.01')+F('.01')+F('.015'))-2*F('.00047')
q=N*gap**2/(2*F('1.8')**2)
assert exp_lower(q)>(N+1)*10**8
print('720 routes, peak swaps',peak,'audit/science',N//12,N*11//12)
print('passive exponent',z,'active exponent',q)
