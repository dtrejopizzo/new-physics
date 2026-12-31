from fractions import Fraction as F
from math import factorial
n=50000
k=93600
p=F(4,5)**4/2
assert 4*F(3,8)/(1-F(1,2))<4
gap=p-2*F(1,10)**2-F(2*n-k,n)
assert gap>0 and 2*n*gap**2>300
assert sum(F(300**i,factorial(i)) for i in range(301))>10**120
J=F(6,5)*n
fresh=F(412320,7)
v=F(1,200)**2
b=1/(J+1/v)
L=F(16*n,6)
V=8*n
cross=J*v*(1-F(40,10**80))-3*L*v**2
second=J+V*v+J**2*v+6*J*L*v**2+15*L**2*v**3
transfer=1600*v*F(1,10**30)
up=v-2*b*cross+b*b*second+transfer+1600*v*F(1,10**120)
low=(1-F(40,10**80))**2/(fresh+1/v)-transfer
print('skip, overflow margin',p,gap)
print('stored upper rounded up, fresh lower rounded down in 1e-12',int(up*10**12)+1,int(low*10**12))
assert low-up>F(1,10**7)
