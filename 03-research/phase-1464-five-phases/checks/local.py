from fractions import Fraction as Q
from itertools import combinations
from math import factorial
for mod in range(2,6):
    good=[]
    for a in range(mod):
        for b in range(mod):
            phases=(a,-a,b,-b)
            rows=[sum(phases[j] for j in S)%mod for S in combinations(range(4),2)]
            if len(set(rows))==5 and len(set(x%mod for x in phases))==4:
                good.append((a,b))
    print('modulus',mod,'valid pairs',len(good))
    assert (not good if mod<5 else (1,2) in good)
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(55))
u=Q(1,10)
c=5*u*u/9
eta=Q(4,5)
cut=Q(16,1000)
noise=Q(11,10)*u*6/22000
def risk(f):
    B=u*u*f/(16*(u-c*Q(21,16)))+noise
    assert B<u*cut
    return 4*tail(88000*(u*cut-B))
for e in (Q(1,2),Q(9,20),Q(43,100)):
    F=eta**2/(2*(1+e))
    p=risk(F)
    print('minor share',e,'passive tail ceiling ppm',-(-p*10**6//1))
for leak in (Q(1,20),Q(1,10)):
    p=risk(eta**2*(Q(1,3)+leak/6))
    print('reveal probability',leak,'passive tail ceiling ppm',-(-p*10**6//1))
assert risk(eta**2/(2*(1+Q(9,20))))<Q(3,1000)
assert risk(eta**2*(Q(1,3)+Q(1,120)))<Q(9,10000)
assert risk(eta**2/(2*(1+Q(43,100))))>Q(1,100)
