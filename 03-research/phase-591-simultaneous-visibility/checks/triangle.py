from fractions import Fraction as F
def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
def tr(a):
    return tuple(zip(*a))
I=((1,0),(0,1))
Z=((3,0),(0,1))
X=((2,1),(1,2))
A=mul(Z,X)
R=((4,1),(-1,4))
def trace(a):
    return a[0][0]+a[1][1]
def det(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]
assert trace(mul(Z,Z))==trace(mul(X,X))==10
assert mul(tr(R),R)==((17,0),(0,17))
H=mul(tr(R),A)
assert H==tr(H) and H[0][0]>0 and det(H)>0 and trace(H)==34
assert 16*10**6<17*971**2
assert F(4,60)*(1-F(971,1000))>F(19,10000)
print('sum of absolute fringe deficits exceeds 19/10000')
