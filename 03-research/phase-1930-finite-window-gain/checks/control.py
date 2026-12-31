from fractions import Fraction as Q
from itertools import product
d=10**14
S=Q(d,2)
R=10**12*d
assert Q(20000,9*d)<Q(1,10**10)
assert Q(3,10**6)+Q(2*d,R)<Q(4,10**6)
p=Q(4999,10000)
assert Q(1,2)-Q(28,10**6)>p
t=Q(1,125)
for b,var in [(Q(1),(p-Q(1,20))**2),(Q(19,20),0)]:
    reward=(p+t*var-3*t/S)/b-(8/S+8*t*t)/b**2
    assert reward>Q(5008,10000)
    print('b',b,'scaled reward above',int(10**6*reward),'millionths')
gain=Q(5008,10000)/S-Q(10000,9998*d)
assert gain>Q(1,10**17)
print('gain lower bound',gain)
# Squared moduli 0 or 2, phase exponents modulo four
for i,j,k,l in product(range(2),repeat=4):
    counts=[(i,j,k,l).count(a) for a in range(2)]
    total=0
    for phases in product(range(4),repeat=2):
        for mask in product(range(2),repeat=2):
            if all(mask[a] or not counts[a] for a in range(2)):
                total+=4*(1,0,-1,0)[(phases[j]+phases[l]-phases[i]-phases[k])%4]
    assert total==64*((i==j and k==l)+(i==l and k==j))
