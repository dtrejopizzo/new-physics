# Exact Q(i) check, n=3, d=9/4, omega=i.
from fractions import Fraction as F
def add(*xs): return tuple(map(sum,zip(*xs)))
def mul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c
def bar(x): return x[0],-x[1]
def rot(k): return [(1,0),(0,1),(-1,0),(0,-1)][k%4]
def sub(x,y): return add(x,mul((-1,0),y))
def scale(x,n): return mul((F(1,n),0),x)
def coeff(r,h):
    return add(*(mul(rot(j),mul(r[i],bar(r[j]))) for i in range(3)
                 for j in range(3) if i-j==h))
def recover(r):
    # C1 = A + iB, conjugate C-1 times i = A - iB
    a=coeff(r,1)
    b=mul(rot(1),bar(coeff(r,-1)))
    return scale(add(a,b),2),mul(rot(-1),scale(sub(a,b),2)),coeff(r,2)
for k in range(3):
    for row in ([(1,2),(3,-1),(-4,3)],[(1,0),(0,0),(1,0)],[(0,0)]*3):
        r=row.copy()
        r[k]=(12,0)
        G=recover(r)
        assert G==tuple(mul(r[i],bar(r[j])) for i,j in [(1,0),(2,1),(2,0)])
        for (i,j),entry in zip([(1,0),(2,1),(2,0)],G):
            if j==k: assert scale(entry,12)==r[i]
            if i==k: assert scale(bar(entry),12)==r[j]
print('9 algebraic row fixtures passed')
# Worst-case fixed design for the time and exchange integrals.
# d=9/4, beta=4/9. Interval (0,1) avoids zeros of F and F shifted by d.
d=F(9,4)
assert d*F(4,9)==1 and rot(int(4*d))==(0,1)
assert all(0<i*F(1,6)<1 for i in range(1,6))
# Extremal TBL pair: row k=0 scaled by four.
a=[(1,0),(1,-1),(1,0)]
b=list(map(bar,a))
assert coeff(a,1)!=coeff(b,1)
print('scaled TBL first harmonics',coeff(a,1),coeff(b,1))
