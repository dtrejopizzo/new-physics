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
_,d,a,v=same
print('d, amplitude squared, local times',S,d,a,v)
def gram(k,j):return scale(cos[k*j%16],1,256)
def prod(V,W):return add(*(gram(i-j,1) for i in V for j in W))
V,W=range(6),range(2)
det=mul(diff(c(25,64),prod(V,V)),diff(c(49,64),prod(W,W)))
tr=scale(add(c(35,64),prod(V,W)),2)
top=eig(tr,det)
print('leading, trailing times',S,top,diff(tr,top))
pad=(-S//10000,S//10000)
a=add(a,pad)
d=add(d,pad)
l=scale(diff(a,add(v,pad)),4,25)
s=scale(a,4,25)
t=scale(diff(c(1),d),4,25)
z=add(t,c(1,5))
u=diff(c(2,5),t)
gap=mul(diff(root(top),root(a)),diff(root(a),root(diff(tr,top))))
assert gap[0]>S//62500
assert l[0]>0 and s[0]>0
slope=add(scale(mul(l,diff(div(c(2,5),t),div(c(3,5),z))),4),
          scale(diff(div(scale(s,2),sq(u)),div(scale(l,8),u)),1,10))
loss=div(scale(s,12,25),sq(u))
print('residual squared, slope magnitude bound, loss times',S,gap,slope,loss)
assert slope[0]>65*S//100 and loss[1]<S
k=F(1,1250)
assert F(4,25)*(k*F(65,100)*F(4,1250)-k*k)>F(1,10**7)
