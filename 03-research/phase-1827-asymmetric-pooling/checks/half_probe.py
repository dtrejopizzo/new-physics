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
# Divide the EV endpoint increment by x before interval evaluation.
def increase(x,s,l,t,z,h):
    y=mul(l,x)
    u=add(h,y)
    i=div(scale(s,2),h)
    base=scale(mul(sq(l),add(div(c(1),diff(t,y)),div(c(1),diff(z,y)))),4)
    # 2 u(s+4 l² x)-8 l s x - i (u²-s x)
    numerator=add(scale(mul(u,sq(l)),8),scale(mul(l,s),-6),
                  mul(i,diff(s,mul(l,add(h,u)))))
    rad=div(numerator,diff(sq(u),mul(s,x)))
    tan=div(add(scale(sq(l),8),scale(mul(s,add(c(2),scale(x,7,25))),14,25),neg(mul(i,l))),u)
    return add(base,tuple(map(max,rad,tan)),scale(i,-7,25))
def case(x):
    return add(*(scale(increase(x,*law),weight,25) for weight,law in zip([4,9,12],laws)))
cells=[case((c(i,1024)[0],c(i+1,1024)[1])) for i in range(256)]
print('residual millionths lower, upper',min(t[0] for t in cells)*10**6//S,1+max(t[1] for t in cells)*10**6//S)
print('edge residual times scale',case(c(1,4)))
assert min(t[0] for t in cells)*1000>228*S and max(t[1] for t in cells)*1000<305*S
assert case(c(1,4))[0]*1000>301*S
