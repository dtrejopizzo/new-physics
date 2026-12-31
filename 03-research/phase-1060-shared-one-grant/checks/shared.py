from fractions import Fraction as F
from math import factorial
d=F(4,5)
p=F(9,16)*d*d
assert p==F(9,25)
assert 4/(1-F(9,16))<4**2
assert F(3,4)*F(2,3)==F(1,2)
n=50000
k=85000
gap=p-F(2,100)-F(2*n-k,n)
assert gap>0 and 2*n*gap**2==160
assert sum(F(160**i,factorial(i)) for i in range(161))>10**60
v=F(1,200)**2
J=F(6,5)*n
b=1/(J+1/v)
L=F(32*n,6)
V=32*n
cross=J*v*(1-F(40,10**80))-3*L*v**2
second=J+V*v+J**2*v+6*J*L*v**2+15*L**2*v**3
up=v-2*b*cross+b*b*second+1600*v*(F(1,10**30)+F(1,10**60))
for extra in (0,F(1,7)):
    fresh=k*F(3,5)+(2*n-k)*(F(2,7)+extra)
    low=(1-F(40,10**80))**2/(fresh+1/v)-1600*v*F(1,10**30)
    print(p,extra,int(up*10**12)+1,int(low*10**12))
    assert up<low
