from fractions import Fraction as F
from math import isqrt
def bounds(x):
    a=F(isqrt(int(x*10**20)),10**10)
    b=a+F(1,10**10)
    assert a*a<=x<b*b
    return a,b
for k in (64,128,256,512,1024,4096,16384):
    upper=2*k+4+F(24,2*k+1)
    assert upper<4*k
    N=k-6*(k.bit_length()-1)
    D=bounds(F(48*k,2**(k-N)))[1]
    assert 16*D*D*(N+2)<1
    f=1-(2*N+1)*D*F(3,2)
    assert f>0
    radius=bounds(F(2*(N-1)))[0]*f
    lower=F(0)
    for j in range(min(N-2,40)):
        r=bounds(F(2*j+1))[1]
        if radius>r:lower+=(radius-r)**2/2**(j+1)
    print(k,N,int(lower*1000/k),-int(-upper*1000//k))
