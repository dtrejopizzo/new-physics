from fractions import Fraction as F
from itertools import product
a,b,c=F(7,16),F(3,16),F(3,16)
assert a*a+6*b*b+c*c==a
det=a*c+3*b*b
assert det==F(3,16)
margin=(det/a+1)/4
assert margin==F(5,14)
# Fourier extraction on the two binary choices of rails
bits=list(product(range(2),repeat=2))
cos=(1,0,-1,0)
for i,j in product(bits,repeat=2):
    dif=[x-y for x,y in zip(i,j)]
    v=sum(cos[(s+t)%4]*cos[(s*dif[0]+t*dif[1])%4] for s,t in product(range(4),repeat=2))
    assert v==(8 if dif in ([1,1],[-1,-1]) else 0)
norm=2+F(sum(abs(cos[(s+t)%4]) for s,t in product(range(4),repeat=2)),4)
assert margin/norm==F(5,56)
for n in (2,3):
    patterns=list(product(range(2),repeat=n))
    for p,q in product(patterns,repeat=2):
        assert sum((-1)**sum(a*(x+y) for a,x,y in zip(mask,p,q)) for mask in patterns)==2**n*(p==q)
def cost(n):
    return sum(2*sum(m) for m in product(range(2),repeat=n))
print('determinant margin, response floor',margin,margin/norm)
print('density pi gates',cost(3)+(6+3*15)*cost(2))
