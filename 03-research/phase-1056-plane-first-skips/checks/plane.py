from fractions import Fraction as F
from math import factorial
n=50000
d=F(4,5)
m=3*d/4
saving=2*m*m+d*(1-m)
assert 1-saving/2==F(12,25)
e=F(1,25)
k=53000
gap=(1-e)*(saving-F(2,100))-F(2*n-k,n)
assert gap>0 and n*gap**2/2>35
assert sum(F(35**i,factorial(i)) for i in range(121))>10**14
J=F(6,5)*n
fresh=k*F(3,5)+(2*n-k)*(F(2,7)+F(1,7))
v=F(1,200)**2
b=1/(J+1/v)
L=F(16*n,6)
V=8*n/e
cross=J*v*(1-F(40,10**80))-3*L*v**2
second=J+V*v+J**2*v+6*J*L*v**2+15*L**2*v**3
up=v-2*b*cross+b*b*second+1600*v*(F(1,10**30)+F(1,10**14))
low=(1-F(40,10**80))**2/(fresh+1/v)-1600*v*F(1,10**30)
print(saving,gap,fresh)
print(int(up*10**12)+1,int(low*10**12))
assert 100*up<93*low
