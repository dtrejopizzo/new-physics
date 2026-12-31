from fractions import Fraction as F
from itertools import product
from math import factorial
d=F(4,5)
p=F(9,16)*d*d
# Conditional signs, squared norm of each normalized Walsh coefficient.
matrix=[[F(0),F(0)] for _ in range(2)]
for occ in product([0,1],repeat=2):
    r=sum(occ)
    weight=d**r*(1-d)**(2-r)
    scale=1-F(9,16)*occ[0]*occ[1]
    assert F(3,4)*r*r/scale<=9
    chars=[(1,)+(a*occ[0],b*occ[1]) for a,b in product([-1,1],repeat=2)]
    for i,j in product(range(3),repeat=2):
        assert sum(c[i]*c[j] for c in chars)==4*(1,*occ)[i]*(i==j)
    for _,a,b in chars:
        z=(a+b,a-b)
        for i,j in product(range(2),repeat=2):
            matrix[i][j]+=weight*scale/4*F(3,4)/scale*z[i]*z[j]
assert matrix==[[F(6,5),0],[0,F(6,5)]]
print(matrix)
n=50000
k=85000
gap=p-F(4,100)-F(2*n-k,n)
assert gap>0 and 2*n*gap**2==40
assert sum(F(40**i,factorial(i)) for i in range(61))>10**16
v=F(1,200)**2
J=F(6,5)*n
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
