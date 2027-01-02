from fractions import Fraction as F
from math import factorial
from itertools import product
def tail(t):
    return 1/sum(t**k/factorial(k) for k in range(65))
def law(ds):
    p={0:F(1)}
    for d in ds:
        p={i:(1-d)*p.get(i,0)+d*p.get(i-1,0) for i in range(len(p)+1)}
    return p
for eta in (F(1,2),F(99,100)):
    ds=[(1-eta)*f for f in (0,F(1,3),F(1,2),1)]
    for j in range(len(ds)):
        p=law(ds[:j]+ds[j+1:])
        base=law(ds)
        occ=law([x+eta*(i==j) for i,x in enumerate(ds)])
        mean=0
        for a,b in product(base,repeat=2):
            diff=occ[a]*base[b]-base[a]*occ[b]
            assert diff*(a-b)>=0
            mean+=((a>b)-(a<b))*occ[a]*base[b]
        assert mean==eta*sum(x*(x+p.get(i+1,0)) for i,x in p.items())
assert tail(F(7))<F(1,1001)
assert 2*F('.917')**8<1<2*F('.918')**8
e=32*eta**4*F('.00001')
assert eta**4*F('2.646')-2*e>F('2.54')
assert eta**4*F('.163')+F('3.415')*e<F('.16')
assert (F(384,15000)+F('.16')**2)/F('2.25')+8*tail(F(3750)/(192+F(28,3)))<F('.024')
assert tail(4500*F('.27')**2/32)+tail(F(25))<F('.00004')
assert 8*15000*F('.001')==120
print('count identities OK, necessary threshold in (.917,.918)')
print('risk < .024, local errors < .00004, expected ancillary number <= 120')
