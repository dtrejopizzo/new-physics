from fractions import Fraction as F
from itertools import combinations
def trig(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
def wedge(u,v):
    return [u[i]*v[j]-v[i]*u[j] for i,j in combinations(range(4),2)]
def pf(a):
    return a[0]*a[5]-a[1]*a[4]+a[2]*a[3]
def norm2(a):
    return sum(x*x for x in a)+2*abs(pf(a))
def dot(u,v):
    return sum(x*y for x,y in zip(u,v))
def test(u,v):
    a,b=trig(u);c,d=trig(v)
    h=wedge([a,0,b,0],[0,c,0,d])
    g=[1,0,0,0,0,0]
    k=max(0,a*c-b*d)
    R=[x-k*y for x,y in zip(h,g)]
    for m in (F(-2),F(-1,5),0,k,1,2):
        assert norm2([x-m*y for x,y in zip(h,g)])==1+m*m-2*m*a*c+2*abs(m)*b*d
    # Support witness in observed coordinates. For large angles mix
    # the target bivector and its complementary plane.
    if k:
        z=a*d+b*c
        w=[0,0,1,-1,0,0]
    else:
        z=1
        t=a*c/(b*d) if b*d else 0
        star=[h[5],-h[4],h[3],h[2],-h[1],h[0]]
        w=[x-t*y for x,y in zip(h,star)]
    assert w[0]==0 and dot(h,w)==z and norm2(R)==z*z
    # Both squared singular values <=1 by their sum and product.
    assert dot(w,w)<=2 and 1-dot(w,w)+pf(w)**2>=0
    x=min(1,b*d/(a*c)) if a*c else 1
    y=-a*c*x/(b*d) if b*d else 0
    assert abs(y)<=1 and a*c*x+b*d*y==0
    return k,z,x
for i in range(33):
    for j in range(33):
        test(F(i,32),F(j,32))
print('1089 rational angle pairs passed')
for a,b in [(0,0),(0,F(1,10)),(F(1,10),F(1,10)),(F(1,2),F(1,2)),(1,0)]:
    print(a,b,*test(F(a),F(b)))
