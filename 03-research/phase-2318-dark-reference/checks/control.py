from fractions import Fraction as F
from itertools import product
for x,y in product(range(-3,4), repeat=2):
    def power(a,b):
        return (x+a)**2+(y+b)**2
    assert power(1,0)-power(-1,0)==4*x
    assert power(0,1)-power(0,-1)==4*y
print("cycles",49)
def test(p,q,n,a,b):
    if n==0:
        return abs(p-q),abs(p-q)
    left=test(p*a,q*b,n-1,1-a,b)
    right=test(p*(1-a),q*(1-b),n-1,a,1-b)
    full=left[0]+right[0]
    stop=abs(p-q) if p>2*q or q>2*p else left[1]+right[1]
    return full,stop
for i,j in product(range(9),repeat=2):
    f,s=test(1,1,7,F(i,8),F(j,8))
    assert s<=f<=3*s
print("trees",81)
