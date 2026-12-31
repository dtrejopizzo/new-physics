from fractions import Fraction as F
N,m,n=50000,1800,39600
c=F(92,100)
q=F(199,200)**8
def up(x):
    return F(-(-x*10**18//1),10**18)
def shortage(M,k,p,z):
    # M multiple of 100, Markov at z<1
    assert M%100==0 and 0<z<1
    h=100*k//M
    return up((1-p+p*z)**100/z**h)**(M//100)/z**(k-h*(M//100))
for x in [shortage(8500,m,q/4,F(6,7)),shortage(41500,n,q,F(6,7))]:
    print('shortage upper trillionths',-(-x*10**12//1))
    assert x<F(1,10**6)
v=1-c*c
risk=(F(24,n)+v/m+2*v/(N-m))/c**2+F(3,10**6)
print('upper risk millionths',-(-risk*10**6//1))
assert risk<F(830,10**6)
