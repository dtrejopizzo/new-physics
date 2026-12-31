from fractions import Fraction as F
from math import comb
M,d=40,8
N=d*(M-1)
a=[1]
for _ in range(d):
    b=[0]*(len(a)+M-1)
    for i,v in enumerate(a):
        for j in range(M):
            b[i+j]+=v
    a=b
assert len(a)==N+1
for k in range(d+1):
    moments={sum(a[i]*comb(i,k) for i in range(j,N+1,M)) for j in range(M)}
    assert (len(moments)==1)==(k<d)
    if not k:
        assert moments=={M**(d-1)}
leak=(1-F(99,100)**(M-1))**d
c=1-F(22,7)**2/(2*M*M)
err=1-c*(F(9938,10000)-leak)
assert err<F(1,100)
print('M d N',M,d,N)
for name,x in [('tap',leak),('ideal orbit error',err),('peak times T',4*F(22,7)*N/M),('slew times T squared',4*F(22,7)**2*N/M)]:
    print(name,'upper in millionths',-(-x*10**6//1))
