from fractions import Fraction as F
from math import comb
from itertools import zip_longest
def add(p,q):
    return [x+y for x,y in zip_longest(p,q,fillvalue=0)]
def scale(p,k):
    return [k*x for x in p]
def mul(p,q):
    r=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            r[i+j]+=x*y
    return r
def sq(p):
    return mul(p,p)
def diff(p):
    return [j*x for j,x in enumerate(p) if j]
def primitive(p):
    return [0]+[F(x,j+1) for j,x in enumerate(p)]
def at(p,y):
    r=0
    for x in p[::-1]:
        r=r*y+x
    return r
a=[(-1)**(j//2)*comb(3,j//2) if j%2==0 else 0 for j in range(7)]
def bound(b):
    z=primitive(add(sq(a),sq(b)))
    S=at(z,1)-at(z,-1)
    h=add([F(1,4)],scale(add(z,[-at(z,-1)]),F(3,4)/S))
    assert at(h,1)==1 and at(h,-1)==F(1,4)
    def num(p):
        for j in range(3):
            p=add(mul(diff(p),h),scale(mul(p,diff(h)),F(-2*j-1,2)))
        return p
    g=primitive(add(sq(num(a)),sq(num(b))))
    upper=0
    for i in range(-16,16):
        l,r=F(i,16),F(i+1,16)
        upper+=(at(g,r)-at(g,l))/at(h,l)**7
    return upper*F(3,4)/S/6**6
for b in ([0]+scale(a,3),[0,0]+scale(a,12)):
    u=bound(b)
    assert u<F(11,10)**2
    print("quadrature degree",len(b)-7,"third derivative energy below",F(u*10000//1+1,10000))
L=F(1184,1000)
D=F(11,10)
e2=(L/10000)**2+(D*F(2,100)/8**3)**2+(3*D/32**3)**2
assert e2<F(162,1000000)**2
total=F(162,1000000)+L/100000+F(3,4)*F(12,1000)**2
assert total<F(3,10000)
print("periodic L2 error below 162/1000000")
print("cell error including memory and clock below",total)
