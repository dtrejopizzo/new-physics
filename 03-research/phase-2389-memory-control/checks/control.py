from fractions import Fraction as F
from itertools import product
from math import factorial
p,v,h=F('.4'),F('.001'),F('.6')
q=p+(1-p)*v*v
x,y=F(3,5),F(4,5)
m=[F(0),F(0)]
for i,j,s,k in product((-1,1),(-1,1),(-1,1),(0,1)):
    prob=(1+i*v)/2*(p*(i==j)+(1-p)*(1+j*v)/2)
    m[k]+=prob*(1+s*i*j*(x,y)[k])/4*2*s
assert m==[q*x,q*y]
n=25000
for B,a,limit in [(2,h,'.071'),(4,1,'.101')]:
    risk=4*B*B/(n*a*a*q**4*(1-F('.08')**2/2)**2)
    assert risk<F(limit)
    print(B,risk)
u=n*F('.13')**2/64
assert sum(u**i/factorial(i) for i in range(16))>400
print('coverage > 99 percent')
