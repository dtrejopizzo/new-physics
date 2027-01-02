from fractions import Fraction as F
for k in range(80,96):
    v=F(k,100)
    terms=(v/2,-v/2)
    assert sum(terms)==0 and sum(map(abs,terms))==v
    # Partial transpose on the crossed branch/tag sector.
    x,y=1,-1
    assert (v*y/2,v*x/2)==(-v*x/2,-v*y/2)
assert F(4,100)**2==F(16,10000)
assert 2*F(11,10000)**12<F(1,10**30)
print("16 visibility cases; hidden floor 1/625; complement bound OK")
