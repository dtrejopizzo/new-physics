from fractions import Fraction as F
from math import factorial
d,T,a=64,50000,F(4,5)
entries={}
for i in range(d):
    for j in range(d):
        left,right=((1,j),(0,i)),((0,i),(1,j))
        row,col=(left[0],right[1]),(right[0],left[1])
        assert row[0]==row[1] and col[0]==col[1]
        entries[row,col]=a/(4*d*d)
assert len(entries)==d*d and sum(entries.values())/d==a/(4*d)
p,r,n,delta=F(1,2),a/2,T//4,F(1,5)
z=n*delta**2*r*r/2
u=4*p/(n*(1-delta)**2*r*r)+8/sum(z**j/factorial(j) for j in range(60))
u+=8*T*(F(22,7)/200000)**2
l=1/(1+T*a*a/(2*d))
assert l==F(1,251) and u<F(1662,10**6) and u/l<F(418,1000)
print('gated upper ppm',int(u*10**6)+1,'local lower',l,'ratio upper ppm',int(u/l*10**6)+1)
