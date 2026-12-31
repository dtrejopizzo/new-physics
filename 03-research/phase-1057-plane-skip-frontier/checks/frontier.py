from fractions import Fraction as F
from math import factorial
n=50000
d=F(4,5)
m=3*d/4
saving=2*m*m+d*(1-m)+d*m/4
assert saving==d+m*m
assert 1-saving/2==F(21,50)
e=F(1,25)
k=47000
gap=(1-e)*(saving-F(2,100))-F(2*n-k,n)
assert gap>0 and n*gap**2/2>28
assert sum(F(28**i,factorial(i)) for i in range(121))>10**11
J=F(6,5)*n
fresh=2*n*F(2,7)+k*F(16,35)
v=F(1,200)**2
b=1/(J+1/v)
L=F(16*n,6)
V=8*n/e
cross=J*v*(1-F(40,10**80))-3*L*v**2
second=J+V*v+J**2*v+6*J*L*v**2+15*L**2*v**3
up=v-2*b*cross+b*b*second+1600*v*(F(1,10**30)+F(1,10**11))
low=(1-F(40,10**80))**2/(fresh+1/v)-1600*v*F(1,10**30)
print(saving,gap,fresh)
print(int(up*10**12)+1,int(low*10**12))
assert 1000*up<904*low
