"""Integer enclosures. Each pair bounds a real times S."""
from itertools import combinations
from math import isqrt
from fractions import Fraction as F
S=10**42
def c(x,y=1):
    return x*S//y,-((-x*S)//y)
def add(*args):return tuple(map(sum,zip(*args)))
def neg(a):return -a[1],-a[0]
def mul(a,b):
    z=[x*y for x in a for y in b]
    return min(z)//S,-((-max(z))//S)
def scale(a,x,y=1):return mul(a,c(x,y))
def root(a):
    assert a[1]>=0
    return isqrt(max(0,a[0])*S),isqrt(a[1]*S)+1
def eig(t,d):
    return scale(add(t,root(add(mul(t,t),scale(d,-4)))),1,2)
r=root(c(2))
cos=[c(1),scale(root(add(c(2),r)),1,2),scale(r,1,2),
     scale(root(add(c(2),neg(r))),1,2),c(0)]
cos+=list(map(neg,cos[-2::-1]))
cos+=cos[-2:0:-1]
def div(a,b):
    assert b[0]>0
    return mul(a,(S*S//b[1],-(-S*S//b[0])))
def gram(k,d):return scale(cos[k*d%16],1,256)
L=c(35,64)
def score(m,h):return add(scale(m,8,25),scale(h,4,3))
def fourier(V,d):
    vv=add(*(gram(i-j,d) for i in V for j in V))
    gg=add(*(gram(i-j,d) for i in (0,1) for j in (0,1)))
    vg=add(*(gram(i-j,d) for i in V for j in (0,1)))
    D=mul(add(c(25,64),neg(vv)),add(c(49,64),neg(gg)))
    same=eig(scale(add(L,vg),2),D)
    mixed=eig(add(scale(L,13,25),scale(vg,-12,25)),scale(D,36,625))
    assert same[1]<88932*S//100000 and mixed[1]<20954*S//100000
    if d>1:
        assert same[1]<688*S//1000 and mixed[1]<20439*S//100000
L=c(35,64)
for j in range(1,9):fourier(range(6),j)
assert F(20439,100000)/(1+F(50,39)*F(20439,100000))<F(16196,100000)
D=10**8
def up(a,b):return -(-a//b)
def cells(f,m,h,W,a):
    # Units D for every scalar.
    for j in range(160):
        d=j*D//256
        e=(j+1)*D//256
        t=4*(D-e)//25
        z=t+D//5
        c=6*D//25+4*d//25
        C=6*D//25+up(4*e,25)
        cap=up(min(f*m*(3*D+2*e)/3,f*h*D,f*W*e),1)
        for k in range(16):
            lo=k*cap//16
            s=up((k+1)*cap,16)
            for l in (lo-up(a*e,1),min(up(s,2),up(a*(D-d),1))):
                yield t,z,c,C,s,l
def limit(x,y,row):
    t,z,c,C,s,l=row
    low=min(l*x,l*y)//D
    high=up(max(l*x,l*y),D)
    u=c+low
    v=up(4*l*l*y,D*D)
    den=u*u-s*y
    assert t>high and u>0 and den>0
    base=up(v*D,t-high)+up(v*D,z-high)
    radial=up(2*D*((C+high)*(s+v)-4*s*low),den)
    tangent=up(2*(v*D*D+s*(D+up(7*y,25))**2),u*D)
    return base+max(radial,tangent)
same=F(68505,100000),F(88932,100000),F(2)
rows=[list(cells(f,*same,f)) for f in (F(4,25),F(16,225))]
rows.append(list(cells(F(4,9),F(16196,100000),F(20954,100000),F(13,25),F(4,25))))
n=64
total=0
for j in range(n):
    x=j*D//(4*n)
    y=up((j+1)*D,4*n)
    total+=((n-j)**5-(n-j-1)**5)*sum(w*max(limit(x,y,row) for row in rows[i]) for i,w in enumerate((4,9,12)))
info=F(total,25*D*n**5)
b=F(7,25)
risk=(2+b/24)**2/(info+(F(320,3)+4*b+b*b/24)/5000)
print('information upper millionths',up(info*10**6,1))
print('scaled risk lower millionths',risk*10**6//1)
assert F(58,100)<info<F(604,1000)
assert F(6474,1000)<risk<F(7)
