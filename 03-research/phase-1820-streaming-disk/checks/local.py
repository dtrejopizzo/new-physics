from fractions import Fraction as F
from math import prod
M=66660
N=99990
B=5555
n=8192
assert M%B==0 and M*3==N*2 and n//2+3*B<32768
def c(k):
    return prod(F(n-i,n+1+i) for i in range(k))
w=F(2,3)
d=F(1,16)
h=F(1,25)
p=F(1,10000)
var=F(n*n,4*(2*n-1))
W=max((1+c(4*j))/2/c(2*j)**2-1 for j in (2,3))
def q(e):
    return e**2/2
def f(e):
    return e*(2-e)/2
def cert(lo,hi):
    den=(1-h)*(1+w)*q(lo)
    assert M*q(lo)*h*h/(2*(1-q(lo)))>=24
    base=q(hi)+w*w*f(hi)
    A=(base*(1+1/c(6)**2)+var/(9*B)+max(0,(B-1)*((1+w)*q(hi))**2*W-q(lo)*(1-w*w)))/(M*den**2)
    err=4*(p*p+p/M)/den**2
    upper=A*F(21,20)+21*err+4*F(3,8)**24
    lower=4/(N*(hi/(2-hi))**2/(1-3*d/2)+20/d**2)
    return upper,lower
pairs=[cert(F(i,10000),F(i+1,10000)) for i in range(7900,8100)]
print('risk units 1e-9 upper ceil',int(max(a for a,b in pairs)*10**9)+1,'lower floor',int(min(b for a,b in pairs)*10**9))
print('minimum improvement basis points',int(min(1-a/b for a,b in pairs)*10000))
assert all(a*100<b*95 for a,b in pairs)
