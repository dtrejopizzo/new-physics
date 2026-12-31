from fractions import Fraction as F
from math import comb
a=F(2,5)
def bound(N):
    n=8*N
    return sum(F(comb(4,k)*comb(n-4,4-k),comb(n,4))*a**(4-k)*(1-a**k if k<4 else 1)/a**4 for k in range(1,5))
R=F('.004')**2
V=bound(100000)
lo,hi=F('.63118'),F('.63246')
assert lo**4<a*a*F('.992') and hi**2>a
D=(hi-lo)**2/8*(1/(1+lo)+1/(1-hi))
n=1600000
lower=sum((-D/2)**j*comb(n,j) for j in range(4))
assert lower>F('.57')
assert V/(V+R)<F('.653')
print('relative lower floor ppm',int(lower*10**6))
for N in (10000,100000,200000):
    v=bound(N)
    rel=v/(v+R)
    print('N, relative upper ceiling ppm',N,-(-rel//F(1,10**6)))
    if N==10000:
        disk=(F(112,90000)+rel*R)/F('.992')**2
        assert disk<F('.00129')
        print('disk ceiling billionths',-(-disk//F(1,10**9)))
    if N==200000: assert rel<F('.5')
assert F(309,2)/3==F('51.5')
