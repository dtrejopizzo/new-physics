from fractions import Fraction as F
from math import factorial
N=100000
def check(W):
    L=W+2
    h=[(z*(L-z))**2 for z in range(L+1)]
    Z=sum(t*t for t in h)
    assert 3000*Z>=L**9
    b=[h[z]**2+h[z+1]**2 for z in range(W+2)]
    scale=10**30
    total=0
    for z in range(W+1):
        cross=h[z+1]**2-h[z]*h[z+2]
        num=(b[z]+b[z+1])*cross**2
        den=2*Z*b[z]*b[z+1]
        total+=(num*scale+den-1)//den
    C=F(total,scale)
    assert C*L**4<=2000000
    tail=F(8*N*N,1)/sum(F(100)**j/factorial(j) for j in range(100))
    risk=F(17594339,10**12)+2*N*C+tail
    print(W,'scaled cost ceiling',int(C*L**4)+1,'risk upper trillionths',int(risk*10**12)+1)
    return risk
for W in (2400,12000,16000,20000):
    check(W)
assert check(12100)<F(176,10**7)
