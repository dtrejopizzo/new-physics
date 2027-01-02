from fractions import Fraction as F
for i in range(101):
    h=F(i,100)
    q=1-h
    assert [1-2*q+q*q,-h+h*q,-h+h*q,h*h]==[h*h*t for t in (1,-1,-1,1)]
h,b,e=F(4,5),F(1,10),F(521,10**6)
m,N=20000,100000
c=1-2*(F(4,m)+4*e**2)/(h*b)**2
lower=F(N-m,N)*(h*c-3*e/2)
assert lower>F(599,1000)
assert h**4*3/4<F(555,1000)**2
print("pilot-inclusive lower", lower, "oracle quadratic squared", h**4*3/4)
