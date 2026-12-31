"""Exact tensor quadratic Bernstein certificate."""
from fractions import Fraction as F
from itertools import product
grid=list(product(range(3),repeat=3))
def poly(t,f,x,a,ext,axis):
    w=min(t,2-t)**2 if ext else F(0)
    h=(t*t+w)/2
    e=t-h
    A=F(133,100)*t-F(33,100)*h+2*w
    B=F(133,100)*t-F(33,100)*h-w/2
    b=F(4,5) if a==F(3,5) else F(1)
    off=2*b*t-b*b*B
    L=(2*a*t-a*a*A+off)/2 if axis else off
    D=(a*a*w+(b-a)**2*t*t)/4*(x/3+13*x*x/15)
    cost=e*(17*x/60+49*x*x/50)+D
    s=1-f/3
    return (2*x*x+(1-x*x)*(s*s*L+4*f/3-2*f*f/9)
            -8*f*(1-f)/45-s*s*cost-3*e*x*x/50-2*(t+f)/3)
def certify(box,a,ext,axis,depth=0):
    def pt(i):
        return tuple(l+(r-l)*j/2 for (l,r),j in zip(box,i))
    v={i:poly(*pt(i),a,ext,axis) for i in grid}
    assert all(isinstance(z,F) for z in v.values())
    for d in range(3):
        for i in grid:
            if i[d]==1:
                v[i]=2*v[i]-sum(v[i[:d]+(k,)+i[d+1:]] for k in (0,2))/2
    if min(v.values())>=0:
        for i in product((0,2),repeat=3):
            t,f,x=pt(i)
            assert v[i]>0 or (t,f,x)==(0,0,0) or (t,f)==(2,1),(pt(i),v[i])
        return 1
    assert depth<15,(box,a,ext,axis,min(v.values()))
    d=depth%3
    l,r=box[d]
    mid=(l+r)/2
    return sum(certify(box[:d]+(part,)+box[d+1:],a,ext,axis,depth+1)
               for part in ((l,mid),(mid,r)))
for l,r,a in [(0,5,6),(5,10,5),(10,13,5),(13,17,8),(17,20,10)]:
    box=((F(l,10),F(r,10)),(F(0),F(1)),(F(0),F(1)))
    print(l,r,a,"tenths, certified boxes",sum(certify(box,F(a,10),i,j)
          for i,j in product(range(2),repeat=2)))
def margin(t,z):
    return 9*t*t-(5*t-2)*(7*t*t/100+43*t/25+82*z/25)
u=F(53,100)
for l,r,fun in [(F(1),F(7,5),lambda t:u*u),(F(7,5),4*u,lambda t:(4*u-t)**2/2)]:
    a,b,c,d=[margin(t,fun(t)) for t in [l,(2*l+r)/3,(l+2*r)/3,r]]
    B=(27*b-8*a-d)/6
    C=(27*c-a-8*d)/6
    coeff=[a,(2*B-C)/3,(2*C-B)/3,d]
    print("cubic minimum coefficient",min(coeff))
    assert min(coeff)>0
