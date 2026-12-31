from fractions import Fraction as Q
from itertools import product
grid=[Q(i,8) for i in range(-8,9)]
for a,b,t in product(grid,grid,[Q(1,2),Q(-1,3)]):
    j=(a+b)/2
    f=(a/(1+t*a)+b/(1+t*b))/2
    assert (j-f*(1+t*j))*(1+t*a)*(1+t*b)==t*(a-b)**2/4
    assert abs(j)<=1
print('tilted residual entries',len(grid)**2*2)
for x in grid:
    assert (Q(1,2)+x/4)*(Q(1,2)-x/4)-Q(1,16)>0
assert (Q(1,2)+Q(2,4))*(Q(1,2)-Q(2,4))-Q(1,16)<0
print('forced preparation determinant',-Q(1,16))
