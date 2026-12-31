from fractions import Fraction as F
from math import comb
def power(n):
    return [(-1)**(j//2)*comb(n,j//2) if j%2==0 else 0 for j in range(2*n+1)]
def diff(a):
    return [j*a[j] for j in range(1,len(a))]
def inner(a,b):
    return sum(F(2*x*y,i+j+1) for i,x in enumerate(a)
               for j,y in enumerate(b) if (i+j)%2==0)
u=power(1)
g=power(5)
v=g
for _ in range(4):
    v=diff(v)
assert inner(u,v)==0
for a in (u,v):
    assert sum(a)==0
    print("time second moment",inner(diff(a),diff(a))/inner(a,a))
d2=inner(g,[1])**2/(6*inner(v,v)*9*2**8)
print("aperture mass upper",d2)
print("squared TV upper",400000*d2)
for j in range(1,1001):
    if 400000*d2<F(j,1000)**2:
        print("TV below",F(j,1000))
        break
assert 400000*d2<F(19,1000)**2
assert F(1,2)*F(8,11)*F(15,16)*F(7,8)**2*F(16,9)/2>F(9,100)
print("capture above 9/100, absolute minimax risk above",1-F(19,1000))
