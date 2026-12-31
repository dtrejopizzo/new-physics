"""Exact pilot and imperfect-decoder identities on a rational grid."""
from fractions import Fraction as F
from itertools import product
grid=[F(-1,2),F(-1,5),F(0),F(1,10),F(3,4),F(1)]
cases=0
for mu in product([F(0),F(1,3),F(1)],repeat=3):
    avg=sum(mu)/3
    for f in grid:
        mass=[sum(mu[i]*((1-f)/3+f*(i==y))/3 for i in range(3)) for y in range(3)]
        assert 3*(mass[0]-mass[2])==f*(mu[0]-mu[2])
        for fit in grid:
            if not fit:
                continue
            for j in range(3):
                out=sum(mass[y]*(1+F(3*(j==y)-1)/fit) for y in range(3))
                assert out-mu[j]==(f/fit-1)*(mu[j]-avg)
                cases+=1
print(cases,'decoder identities OK')
