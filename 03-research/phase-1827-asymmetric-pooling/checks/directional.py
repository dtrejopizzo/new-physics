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
def cm(a,b):
    x,y=a
    z,w=b
    return add(mul(x,z),neg(mul(y,w))),add(mul(x,w),mul(y,z))
def ca(*args):return tuple(add(*t) for t in zip(*args))
def sc(x,r):return tuple(mul(z,r) for z in x)
def dot(a,b):return ca(*(cm((x,neg(y)),z) for (x,y),z in zip(a,b)))
def unit(a):
    r=div(c(1),root(dot(a,a)[0]))
    return [sc(x,r) for x in a]
def kernel(o,i):
    return sc(ca(*[(cos[k*i%16],cos[(4-k*i)%16]) for k in range(o,16)]),c(1,16))
def conj(x):return x[0],neg(x[1])
def mag(x):return cm(x,conj(x))[0]
def diff(a,b):return add(a,neg(b))
def mv(K,g):return [dot(row,g) for row in K]
K,L=[[[kernel(o,i-j) for i in range(16)] for j in range(16)] for o in (6,2)]
def mid(x):return tuple(((a+b)//2,)*2 for a,b in x)
def witness(x,y):
    def raw(P,g):
        return [ca(cm(a,sc(g[0],x)),cm(b,sc(g[1],y))) for a,b in zip(P[0],P[1])]
    def solve(P,g):
        rhs=raw(P,g)
        diag=[scale(mag(i),2,3) for i in g]
        v=rhs
        for _ in range(37):
            f=mv(P,[sc(t,neg(d)) for t,d in zip(v,diag)])
            v=[mid(ca(i,j)) for i,j in zip(rhs,f)]
        return list(map(mid,unit(v)))
    g=L[0]
    for _ in range(55):
        f=solve(K,g)
        g=solve(L,f)
    # Define actual feasible vectors by reprojection and normalization.
    f=unit(mv(K,f))
    g=unit(mv(L,g))
    d=add(*(mul(mag(a),mag(b)) for a,b in zip(f,g)))
    amp=dot(f,raw(K,g))
    cost=add(c(1),scale(d,2,3))
    low=div(mag(amp),cost)
    mu=div(amp[0],cost)
    diag=[sc(cm(a,conj(b)),scale(mu,2,3)) for a,b in zip(f,g)]
    # K (weights-diag) L, in ambient coordinates.
    w=[ca((x if i==0 else y if i==1 else c(0),c(0)),sc(t,c(-1))) for i,t in enumerate(diag)]
    cols=[mv(K,[cm(a,b) for a,b in zip(w,h)]) for h in L]
    Rg=[ca(*(cm(col[i],v) for col,v in zip(cols,g))) for i in range(16)]
    Rf=mv(cols,f)
    sigma=root(mag(dot(f,Rg)))
    frob=add(*(mag(z) for col in cols for z in col))
    small=root(diff(frob,mul(sigma,sigma)))
    err=add(*(root(diff(dot(v,v)[0],mul(sigma,sigma))) for v in (Rg,Rf)))
    top=add(sigma,err)
    cap=add(mul(top,top),scale(add(*(mag(a) for a in diag)),3,2))
    assert sigma[0]>small[1]+S//20 and cap[1]-low[0]<S//10**8
    assert 0<=cap[1]-low[0]<S//10**14
    assert err[1]<S//10**14 and sigma[0]>S//4
    local=add(*(mul(mul(mag(f[i]),mag(g[i])),mul(t,t)) for i,t in enumerate((x,y))))
    return (low[0],cap[1]),d,mag(amp),local
same=witness(c(1),c(1))
mixed=witness(c(3,5),c(-2,5))
print(same[0],mixed[0])
def sq(x):return mul(x,x)
trace=add(scale(same[0],32,75),scale(mixed[0],16,9))
assert trace[0]>578815254761119689*S//10**18 and trace[1]<578815254761119691*S//10**18
print('physical trace times',S,trace)
def law(rec,factor):
    _,d,a,v=rec
    pad=(-S//10000,S//10000)
    s=mul(factor,add(a,pad))
    l=diff(s,mul(factor,add(v,pad)))
    t=scale(diff(c(1),add(d,pad)),4,25)
    return s,l,t,add(t,c(1,5)),diff(c(2,5),t)
laws=[law(same,c(4,25)),law(same,c(16,225)),law(mixed,c(4,9))]
def bound(x,s,l,t,z,h):
    y=mul(l,x)
    u=add(h,y)
    v=scale(mul(sq(l),x),4)
    base=add(div(v,diff(t,y)),div(v,diff(z,y)))
    radial=div(scale(diff(mul(u,add(s,v)),scale(mul(s,y),4)),2),diff(sq(u),mul(s,x)))
    tangent=div(scale(add(v,mul(s,sq(add(c(1),scale(x,7,25))))),2),u)
    return base[1]+max(radial[1],tangent[1])
n=2048
total=0
for j in range(n):
    x=c(7*j,20*n)[0],c(7*(j+1),20*n)[1]
    total+=((n-j)**5-(n-j-1)**5)*sum(w*bound(x,*row) for w,row in zip((4,9,12),laws))
info=F(total,25*S*n**5)
v=F(7,120)
b=F(7,25)
cost=F(1600,21)+4*b+b*b*v
risk=(2+b*v)**2/(info+cost/5000)
print('weighted information upper millionths',1+info*10**6//1)
print('scaled risk lower millionths',risk*10**6//1)
assert risk>F(6566,1000)>F(6555,1000)>4/F(237722428,389501475)
