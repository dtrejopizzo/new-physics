from fractions import Fraction as F
# a+b omega, omega^2=-1-omega.
def mul(x,y):
    a,b=x;c,d=y
    return a*c-b*d,a*d+b*c-b*d
def conj(x):
    a,b=x
    return a-b,-b
def total(xs):
    return tuple(map(sum,zip(*xs)))
one=(1,0);w=(0,1)
rows=[[one,w,mul(w,w)],[one,mul(w,w),w]]
for i,x in enumerate(rows):
    assert total(x)==(0,0)
    for j,y in enumerate(rows):
        assert total([mul(a,conj(b)) for a,b in zip(x,y)])==(3*(i==j),0)
    for z in x:
        assert mul(z,conj(z))==one
print("zero return, two equal weights, squared certificate",F(1,9*6))
for l in (F(0),F(3,5),F(4,5),F(1)):
    # Projection onto symmetric and antisymmetric first-lead lobes.
    P=(l*l,1-l*l,F(0),F(0))
    assert min(P)>=0 and sum(P)==1
    print("return, leakage",l,P[1])
