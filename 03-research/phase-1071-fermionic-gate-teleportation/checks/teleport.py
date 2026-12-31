from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import factorial
# Fourier powers as formal residues, no floating point.
tested=0
for n in range(1,7):
    for k in range(1,n+1):
        for rows in combinations(range(n+1),k):
            for perm in permutations(range(k)):
                x=sum(r*c for r,c in zip(rows,perm))
                y=sum(r*(c+1) for r,c in zip(rows,perm))
                assert (x+sum(rows)-y)%(n+1)==0
                tested+=1
        for l,a,b in product(range(1,n+1),range(2),range(2)):
            assert ((k-a)*(l-b)+k*l+l*a+k*b-a*b)%2==0
print('minor terms',tested)
n0=100000
assert 1-F(864,n0+1)>F(99,100)
print('ancillary electrons per pair',864*n0+1)
p=F(9,25)
n=50000
k=85000
gap=p-F(4,100)-F(2*n-k,n)
assert gap>0 and 2*n*gap**2==40
assert sum(F(40**i,factorial(i)) for i in range(61))>10**16
v=F(1,200)**2
J=F(6,5)*n*F(99,100)
b=1/(J+1/v)
L=F(24*n,6)
V=18*n
cross=J*v*(1-F(40,10**80))-8*L*v**2
second=J+2*V*v+J**2*v+16*J*L*v**2+48*L**2*v**3
up=v-2*b*cross+b*b*second+1600*v*(F(1,10**30)+F(1,10**16))
for extra in (0,F(1,7)):
    fresh=k*F(3,5)+(2*n-k)*(F(2,7)+extra)
    low=(1-F(40,10**80))**2/(fresh+1/v)-1600*v*F(1,10**30)
    print(extra,int(up*10**12)+1,int(low*10**12))
    assert up<low
