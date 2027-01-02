from fractions import Fraction as F
from itertools import product
roots=((1,0),(0,1),(-1,0),(0,-1))
for a in ((1,0,0,0),(1,1,1,1),(1,2,3,4)):
    norm=sum(x*x for x in a)
    p=F(sum(x**4 for x in a),norm**2)
    total=0
    for mask in product(range(4),repeat=4):
        for j in range(4):
            xy=[sum(a[k]*roots[(mask[k]+j*k)%4][d] for k in range(4)) for d in range(2)]
            total+=sum(x*x for x in xy)**2
    assert (p+4*F(total,256*16*norm**2))/5==F(2,5)
for m in range(1,101):
    assert 1-F(2*m*(m+1),2*m*(2*m+1))==F(m,2*m+1)
assert F(".912")**2*F(".36")-F(".0011")>F(".298")
print("phase masks OK, four-mode minimax 2/5, stored lower > .298")
