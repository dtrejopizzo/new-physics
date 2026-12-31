from fractions import Fraction as F
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def jordan(a,b):
    return tuple((x+y)/2 for x,y in zip(mul(a,b),mul(b,a)))
for j in range(1,33):
    z=F(j,64)
    k=F(1,4)
    a=(1,k,k,1)
    c=(1-z*z)/(1-z*z-k*k)
    b=(c+(1-c)*z,-c*k,-c*k,c-(1-c)*z)
    m=((1+z)/2,0,0,(1-z)/2)
    n=(m[0],k/2,k/2,m[3])
    assert jordan(a,m)==n and jordan(b,n)==m
    assert mul(a,b)!=mul(b,a)
    assert (b[3]-b[0])/(2*(c-1))==z
print('32 noncommuting fibers and center coordinates exact')
