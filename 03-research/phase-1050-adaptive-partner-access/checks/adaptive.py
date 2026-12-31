from fractions import Fraction as F
N=100000
P=F(2,7)
T=F(3,5)
lam=min(a*b for a in (F(4,5),F(1,5)) for b in (F(2,5),F(3,5)))
assert lam==F(2,25)
base=F(16904,100)
price=F(1983,1000)
assert base**2>N*P and price**2>(T-P)/lam
for fresh,k,split,L in [(True,20000,2,97),(True,1500,2,135),(False,8,2,99),(False,1,1,136)]:
    J=N*P+k*split*(T-P) if fresh else (base+k*split*price)**2
    z=F(L,10**6)+F(4,10**15)
    assert J*z<4*(1-z/2)**2
    print('fresh' if fresh else 'stored',k,split,J,L)
