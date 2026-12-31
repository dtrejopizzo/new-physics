from fractions import Fraction as F
from math import factorial
d=F(4,5)
n=50000
k=72000
p=d*F(3,4)
gap=p-2*F(1,10)**2-F(2*n-k,n)
assert gap>0 and 2*n*gap**2==40
assert sum(F(40**i,factorial(i)) for i in range(60))>10**16
J=F(6,5)*n
fresh=k*F(3,5)+(2*n-k)*(F(2,7)+F(1,7))
v=F(1,200)**2
b=1/(J+1/v)
L=F(32*n,6)
V=32*n
cross=J*v*(1-F(40,10**80))-3*L*v**2
second=J+V*v+J**2*v+6*J*L*v**2+15*L**2*v**3
transfer=1600*v*F(1,10**30)
up=v-2*b*cross+b*b*second+transfer+1600*v*F(1,10**16)
low=(1-F(40,10**80))**2/(fresh+1/v)-transfer
print('skip, margin, fresh information',p,gap,fresh)
print('stored upper rounded up, fresh lower rounded down in 1e-12',int(up*10**12)+1,int(low*10**12))
assert low-up>F(4,10**7)
