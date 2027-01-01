from fractions import Fraction as F
from math import factorial,prod
count=0
for m in range(1,13):
    grid=[F(j,m) for j in range(m+1)]
    for x in [F(-3,2), F(1,7), F(11,2)]:
        weights=[prod((x-z)/(y-z) for z in grid if z!=y) for y in grid]
        for k in range(m+1):
            assert sum(w*z**k for w,z in zip(weights,grid))==x**k
            count+=1
        assert sum(map(abs,weights))<=(abs(x)+1)**m*m**m*2**m/factorial(m)
    settings=16*(m+1)**4
    for n in [2*settings,3*settings-1,10**7]:
        assert 2*(n//settings)*settings>=n
assert F(9,16)/(1+F(1,1200)**2)>F(1,2)
assert (8+1)**2+50<200
print(count,'exact polynomial identities plus allocation and source checks')
