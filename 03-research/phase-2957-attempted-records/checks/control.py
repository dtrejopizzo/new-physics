from fractions import Fraction as F
from itertools import product
patterns=list(product((0,1),repeat=2))
for a,b,target in product(patterns,patterns,product(patterns,repeat=2)):
    total=0
    for i,j in product(range(2),repeat=2):
        total+=(-1)**(i+j)*int((a[::1-2*i],b[::1-2*j])==target)
    x,y=target
    assert total==(a[0]-a[1])*(b[0]-b[1])*(x[0]-x[1])*(y[0]-y[1])
q=F('.24')
f=(1-3*q)**2+3*q*q
det=q*(1-2*q)
t=F('.38')**2
assert 2*t>f and t*t-f*t+det**2>0
assert F('.96')*F('.5968')>1-2*q>F('.38')
for x,y in product((-1,1),repeat=2):
    coeff=(-(x+y)/F(2),(x+1)/F(2),(y+1)/F(2))
    assert sum(coeff)==1 and max(map(abs,coeff))<=1
    assert tuple(sum(a*b for a,b in zip(coeff,row)) for row in [(-1,1,-1),(-1,-1,1)])==(x,y)
assert 2*F(1,4)**2<=F(1,8)
print('256 pattern tests, four affine vertices OK')
print('q=.24 Gaussian <.38, local .52, illustrative attenuated mean >.572')
