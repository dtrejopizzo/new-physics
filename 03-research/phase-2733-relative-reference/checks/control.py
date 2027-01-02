from fractions import Fraction as F
e=F(1,10**7)
assert F(2,5)**2-F(1,1000)-38*e>F(158,1000)
assert 8*F(22,7)*13<400
assert 4*64==256 and 2*16==32
def product(a,b):
    x,y=a
    u,v=b
    return (x*u+y*v,y*u-x*v)
def rot(a):
    x,y=a
    return ((3*x-4*y)/5,(4*x+3*y)/5)
for i in range(-5,6):
    a=(F(i,10),F(1,4))
    b=(F(1,3),F(i,9))
    assert product(a,b)==product(rot(a),rot(b))
    marks=lambda v:[(2*v[0],0),(0,2*v[1])]
    assert tuple(sum(product(p,q)[j] for p in marks(a) for q in marks(b))/4 for j in range(2))==product(a,b)
print('11 relative products, rotation cancellation and margins OK')
