from fractions import Fraction as F
from math import isqrt
def upper_sqrt(v):
    return F(isqrt(v.numerator*10**14//v.denominator)+1,10**7)
N=P=4
H=2*(N+P)
a,b,c=16000,11000,2000
assert (N-1)*a+N*(b+c)==100000
eta=F(4,5)
p=F(2*(N+2*P),5*H)
v=1/(4*c*p*p)
C=F(8,3)
for bins in [120,240]:
    h=F(N+2*P,bins)
    G=5*(N+P)*(1+8*h/H)
    W=C*(F(4*(2*N-1),b)/eta+4*G/(a*eta)+32*G*(N-1)/(a*b*eta**2*h))
    variance=W*(1+4*upper_sqrt(v)/eta**5)+4*v/eta**6
    clock=4*h*h
    bound=F(1,20)+F(1,400)+F(N,9*P**2)+h/10+clock+upper_sqrt(variance)
    print(bins,int(bound*10**6)+1)
assert bound<F('.39')
