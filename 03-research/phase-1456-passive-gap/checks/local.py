from fractions import Fraction as Q
from math import comb, isqrt
m=16
gap=Q(0)
for n in range(2,m//2+1):
    h=comb(n,2)
    root=isqrt(h-1)+1
    def block(k):
        r=Q(n-k,n)
        a=(11-12*r+4*r*r)/5
        A=Q(2,5)*(m-n)+n*a
        w=Q(2,5)**(m-n)*hweight(k)/m
        return w*A,1-Q(2*m,5)/A,w
    def hweight(k):
        return comb(n,k)*Q(1,5)**k*Q(2,5)**(n-k)
    rows=[block(k) for k in range(3)]
    assert rows[0][1]<rows[1][1]<rows[2][1]<1
    p,t,w=rows[1]
    perp=w*Q(4,5*n)
    double=Q(4,25)*Q(2,5)**(m-1)/m
    cost=min(perp,double/(m//2-n+1),rows[0][0]/root,rows[2][0]/root)
    dist=min(t-rows[0][1],rows[2][1]-t,1-t)
    y=(n-1)*cost
    term=2*comb(m//2,n)*p*y*dist**2/(p+y)
    gap+=term
    print(n,'deficit floor in 1e-12 units',term*10**12//1)
print('total floor in 1e-12 units',gap*10**12//1)
assert gap>Q(42333,10**12)
assert gap<Q(42334,10**12)
