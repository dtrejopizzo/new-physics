from itertools import product,combinations
from fractions import Fraction as F
D={}
for z in product(range(2),repeat=4):
    c=sum(z),z[2]+z[3],z[1]+z[3]
    tests=[z[0]-z[3],z[1]-z[2],sum(z),z[0]*(1-z[3]),z[0]*z[3]*z[1]]
    tests.extend(z[i]*z[j] for i in (0,3) for j in (1,2))
    assert D.setdefault(c,tests)==tests
print('charge labels',len(D))
# A_03 has equal diagonals a and off-diagonal x+iy in row phase gauge.
# With c=1/2 one has x=a-1/2.
for j in range(101):
    a=F(j,100)
    x=a-F(1,2)
    for k in range(-10,11):
        y=F(k,10)
        det=a*a-x*x-y*y
        assert a/2-det/2==F(1,8)+y*y/2
print('triple identities',101*21)
# Frobenius tensor of a rotated singlet relative to its scalar part
for perm in [(0,1,2),(1,2,0),(2,0,1)]:
    for signs in product((-1,1),repeat=3):
        if signs[0]*signs[1]*signs[2]!=1:continue
        trace=sum(signs[i] for i in range(3) if perm[i]==i)
        assert (trace**2==9)==(perm==(0,1,2) and signs==(1,1,1))
print('rotation tests',12)
