from fractions import Fraction as F
from math import factorial
d=64
for k in (1,2,4,8,16,32,64):
    row=[F(k,d) if j%k==0 else 0 for j in range(d)]
    assert sum(row)==1 and d*sum(x*x for x in row)==k
T,n=50000,12500
s=F(98,100)**2
assert 1-(F(d*d-1,12)+F(1,4))/10000>F(965,1000)
r=F(4,10)*F(965,1000)*s
z=n*r*r/50
u=4*(s/2)/(n*F(4,5)**2*r*r)+8/sum(z**i/factorial(i) for i in range(60))
u+=8*T*(F(22,7)/(200000-F(1,100)))**2
l=1/(1+T*F(4,5)**2/d)
print('upper ppm',int(10**6*u)+1,'lower',l,'ratio upper ppm',int(10**6*u/l)+1)
assert l==F(1,501) and u<F(185,100000) and u/l<F(927,1000)
