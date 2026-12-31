from fractions import Fraction as Q
from itertools import product
grid=[Q(i,8) for i in range(9)]
count=0
for w,c,b,q in product(grid,repeat=4):
    if b>q:
        continue
    # b is one-slot coherent probability. q includes incoherent capture.
    code=w*q**4
    contrast=w*c*b**4
    assert contrast<=code<=w
    if code<1:
        assert 0<=(w-code)/(1-code)<=1
    for alpha in (1,Q(1,2)):
        err=w*c-alpha*contrast
        assert 0<=err<=w*c
        assert sum([err/2,err/2])==err
    count+=1
print('admissible tuples',count)
assert 1-Q(1,2)-Q(1,4)**2>Q(1,4)
assert Q(1,3)-Q(1,8)>Q(1,5)
assert Q(71,100)**2>Q(1,2)
floor=Q(99,100)**8
print('contrast fraction lower',floor)
gap=floor*(1-Q(71,100))/4
assert gap>Q(66,1000)
print('late choice gap lower',gap)
