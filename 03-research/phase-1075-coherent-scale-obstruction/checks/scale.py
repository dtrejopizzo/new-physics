from fractions import Fraction as Q
assert Q(141,100)**2<2 and Q(109,100)**2>Q(7,6) and Q(16,5)**2>10
assert Q(141,100)-Q(109,100)==Q(16,50)
for n in (2,8,32,64):
    a=(1-Q(1,4)**n)/(3*n)
    assert a<Q(1,6)
    assert sum((-1)**i for i in range(n))==0
    for s in (Q(1),Q(3,7),Q(4)**(-n//2)):
        zs=[Q(4)**(-i)/s for i in range(1,n+1)]
        assert sum(z/(1+z)**3 for z in zs)<=sum(min(z,1/z) for z in zs)<=Q(8,3)
    print(n,Q(128,3*n),4*n+4)
