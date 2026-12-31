from fractions import Fraction as F
from math import factorial
for m in (2000,3000,4000):
    e=F(2160,(m+2)**2)
    n=50000
    v=F(1,200)**2
    J=60000
    L=4*n
    V=18*n
    A=12*n*e
    b=F(1,100000)
    cross=J*v*(1-F(40,10**80))-8*L*v**2-2*A*v
    second=J+9*n*e+2*V*v+J**2*v+16*J*L*v**2+48*L**2*v**3+4*J*A*v+16*A*L*v**2+2*A*A*v
    assert 2*n*(F(2,100)-e)**2>35
    assert sum(F(35**i,factorial(i)) for i in range(61))>10**14
    up=v-2*b*cross+b*b*second+1600*v*(F(1,10**30)+F(1,10**14))
    print(m,864*m+1,int(up*10**12)+1)
assert up<F(10263929,10**12)-F(1,10**12)
# Cosine-free check of the tridiagonal quadratic form on integer vectors
for size in range(1,15):
    f=[(i+1)*(size-i) for i in range(size)]
    pad=[0]+f+[0]
    norm=sum(a*a for a in f)
    adjacent=sum(a*b for a,b in zip(f,f[1:]))
    assert sum((a+b)**2 for a,b in zip(pad,pad[1:]))==2*(norm+adjacent)
    assert sum((a-b)**2 for a,b in zip(pad,pad[1:]))==2*(norm-adjacent)
