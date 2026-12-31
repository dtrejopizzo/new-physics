from fractions import Fraction as F
from math import comb
N=100000
h=F(1,152)
lower=N*(2-h)**2/(N+303**2*h)
assert lower>F('3.94')
print('individual lower',lower)
for n,b,cap in [(5,2,'3.84'),(10,3,'3.55'),(N,317,'3.005')]:
    norm=comb(4*b,2*b)
    c=F(2*b,2*b+1)
    d=(1+F(2*b*(2*b-1),(2*b+1)*(2*b+2)))/2
    V=F(b*b,4*b-1)
    assert c==F(comb(4*b,2*b+1),norm)
    assert 2*d-1==F(comb(4*b,2*b+2),norm)
    assert V==F(sum(j*j*comb(2*b,b+j)**2 for j in range(-b,b+1)),norm)
    r=(d-c*c)/(c*c)
    assert r==F(4*b+1,8*b*b*(b+1)) and (n-1)*r<=1
    upper=F(3,2)+2*V/n+(1+d/2)/c**2
    assert N%n==0 and upper<F(cap)
    print(n,b,'upper',upper)
    if n==10:
        assert 2*(F(n+b,n)**2+1/c**2)<=F('2.5')**2
e=F('0.0003')
assert F('3.55')+10*F('16.25')*e+N*(5*e)**2<F('3.83')
