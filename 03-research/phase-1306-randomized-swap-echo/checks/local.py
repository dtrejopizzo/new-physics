from fractions import Fraction as F
p=F(22,7)
M,J=12000,10**8
P,d=F(14,1000),F(65,100000)
assert d<P/16 and d>=2*F(M,J) and M*(d-F(M,J))/4>=p/2
for n in (6,16):
    paths=list(range(n))
    exposure=[[F(0)]*n for _ in paths]
    for k in range(n):
        for i,j in enumerate(paths):
            z=(j+(-1)**(k+j))%n
            exposure[i][j]+=P/n-d/2
            exposure[i][z]+=d/2
            paths[i]=z
        assert sorted(paths)==list(range(n))
    assert paths==list(range(n))
    assert all(x==P/n for row in exposure for x in row)
t=P/16-d
gaps=[i for i in range(16) if all(i*P/16+t<=k*P/6-d or k*P/6<=i*P/16 for k in range(1,7))]
assert len(gaps)>=8 and 2*p/4<=M*t and 2*p*p/4<=J*t*t
for a,b in [(140,24*p/5+F(12,100)),(39,p),(197,7*p)]:
    x=F(a,100000)
    assert x>=2*F(M,J) and M*(x-F(M,J))>=b
assert P+F(280+39+197+120,100000)<F(1,49)
assert F(999,1000)**3-F(292,250**2)-F(2,1000)>F(99,100)
assert F(99,100)*(1-F(2,100)**2/2)**12>F(985,1000)
assert P/d*F(100,250)==F(112,13)
assert 858<74*d*250/P<859
print('free gaps',gaps,'uniform exposure, caps, deadline and conditional gain OK')
