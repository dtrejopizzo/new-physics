from fractions import Fraction as F
from itertools import product
m=99948
p=F(4,5)
t=1/(2*(m*p+4))
c=F(9999,10000)
sn=2*t/(1+t*t)
cs=(1-t*t)/(1+t*t)
assert cs*cs+sn*sn==1
gain=p*(c*sn/(m*p+4)-(1-cs))
base=F(1760001995,10**14)
assert F(1760001976,10**14)>F(176,10**7)>base-gain
print('Guaranteed gain in units 1e-14',int(gain*10**14))
print('Risk upper in units 1e-14',int((base-gain)*10**14)+1)
for d in (2,3,7,1391):
    assert all((k%(d+1)==0)==(k==0) for k in range(-d,d+1))
# Unnormalized integer amplitude test, including the two missing endpoints.
for n,d in product(range(9),range(2,8)):
    a=[i+1 for i in range(n+1)]
    r=[(i+1)*(d-i) for i in range(d)]
    get=lambda v,i:v[i] if 0<=i<len(v) else 0
    cross=0
    for s in range(-1,n+d-1):
        A=[get(a,j)*get(r,s+1-j) for j in range(n+2)]
        B=[get(a,j-1)*get(r,s+1-j) for j in range(n+2)]
        cross+=sum(A[j]*B[j+1]-A[j+1]*B[j] for j in range(n+1))
    assert cross==sum(x*y for x,y in zip(r,r[1:]))*(sum(x*x for x in a)-sum(x*y for x,y in zip(a,a[2:])))
print('54 signed interference checks and grid exclusions passed')
