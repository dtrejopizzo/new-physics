from fractions import Fraction as F
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def jordan(a,b):
    return tuple((x+y)/2 for x,y in zip(mul(a,b),mul(b,a)))
z,k=F(1,2),F(1,4)
m=((1+z)/2,0,0,(1-z)/2)
n=(m[0],k/2,k/2,m[3])
A=(1,k,k,1)
c=(1-z*z)/(1-z*z-k*k)
B=(c+(1-c)*z,-c*k,-c*k,c-(1-c)*z)
assert jordan(A,m)==n and jordan(B,n)==m
assert mul(A,B)!=mul(B,A)
assert z*z+4*k*k<1
print(A,B)
