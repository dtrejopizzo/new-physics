from fractions import Fraction as F
lo,hi=F(3141592653589,10**12),F(3141592653590,10**12)
def atan(q):
    s=sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(12))
    return s,s+F(1,25*q**25)
a,b=atan(5)
c,d=atan(239)
assert lo<16*a-4*d<16*b-4*c<hi
H=5*10**8
eps=F(1,10**7)
A=[2*hi*2**i/2**21 for i in range(58)]
assert A[47]<H<2*lo*2**48/2**21
assert (1+eps)*(sum(A)+58*H)+58*H<921902079643
assert (1+eps)*(2*sum(A)+58*H)+58*H<2*10**12
assert 290*hi<1300
assert F(2,10**9)/(1-eps)<F(20000003,10**16)
print('triangles 48 trapezoids 10')
print('duration strictly below',int((1+eps)*(sum(A)+58*H)+58*H)+1)
print('nominal threshold 1/500000000')
