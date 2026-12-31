"""Exact tensor quadratic Bernstein certificate."""
from fractions import Fraction as F
from itertools import product
grid=list(product(range(3),repeat=3))
def poly(t,f,x,a,ext,axis):
    w=min(t,2-t)**2 if ext else F(0)
    h=(t*t+w)/2
    e=t-h
    A=F(13,10)*t-F(3,10)*h+2*w
    B=F(13,10)*t-F(3,10)*h-w/2
    off=2*t-B
    L=(2*a*t-a*a*A+off)/2 if axis else off
    D=(a*a*w+(1-a)**2*t*t)/4*(x/3+13*x*x/15)
    cost=e*(17*x/60+47*x*x/50)+D
    s=1-f/3
    return (2*x*x+(1-x*x)*(s*s*L+4*f/3-2*f*f/9)
            -8*f*(1-f)/45-s*s*cost-3*e*x*x/50-2*(t+f)/3-margin(t,f))
def certify(box,a,ext,axis,depth=0):
    if box[0][0]+box[1][0]>cap: return 0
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
            assert v[i]>0 or (t,f,x)==(0,0,0),(pt(i),v[i])
        return 1
    assert depth<24,(box,a,ext,axis,min(v.values()))
    d=depth%3
    l,r=box[d]
    mid=(l+r)/2
    return sum(certify(box[:d]+(part,)+box[d+1:],a,ext,axis,depth+1)
               for part in ((l,mid),(mid,r)))
cap=1
def margin(t,f):
    return (t+f)/60+t*t/10+f/20
for axis in (0,1):
    print('rank one residual, axis',axis,'boxes',certify(((F(0),F(1)),)*3,F(1,2),1,axis))
cap=2
def margin(t,f):
    return (t+f)/80
for l,r,a in [(0,10,5),(10,13,5),(13,17,8),(17,20,10)]:
    box=((F(l,10),F(r,10)),(F(0),F(1)),(F(0),F(1)))
    print('cap two',l,r,a,"tenths, certified boxes",sum(certify(box,F(a,10),i,j)
          for i,j in product(range(2),repeat=2)))
eta=F(4,5)
for k,gap,radius in [(4,F(1,96),F(3,2000)),(5,F(13,576),F(1,250))]:
    base=2-F(5*k,18)
    error2=16*F(12,25)*radius**2/eta**2
    assert gap>error2 and (gap-error2)**2>4*base*error2
    print('retained',k,'strict radius',radius,'spread threshold',F(k,36)*F(1000,207)-F(k-4,4))
