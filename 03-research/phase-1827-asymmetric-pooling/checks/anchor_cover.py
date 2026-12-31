"""Integer enclosures. Each pair bounds a real times S."""
from itertools import combinations
from math import isqrt
from fractions import Fraction as F
S=10**24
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
def data(j,x,y):
    V,G=[[[kernel(o,i-t) for i in range(16)] for t in (0,j)] for o in (6,2)]
    def B(V,G,u):
        l=sc(dot(G[0],u),x)
        r=sc(dot(G[1],u),y)
        return [ca(cm(a,l),cm(b,r)) for a,b in zip(*V)]
    v=dot(*V)
    g=dot(*G)
    vg=dot([v],[g])[0]
    L=c(35,64)
    t=add(mul(L,add(mul(x,x),mul(y,y))),scale(mul(mul(x,y),vg),2))
    D=mul(add(c(25,64),neg(dot([v],[v])[0])),add(c(49,64),neg(dot([g],[g])[0])))
    m=eig(t,mul(D,mul(mul(x,x),mul(y,y))))
    n=add(t,neg(m))
    assert m[0]>n[1]>n[0]>0
    k=root(div(n,m))
    h=B(V,G,B(G,V,V[0]))
    def singular(r):
        a=unit([ca(u,sc(v,neg(r))) for u,v in zip(h,V[0])])
        return a,unit(B(G,V,a))
    a,b=singular(n)
    f,e=singular(m)
    w=[cm(i,l) for i,l in zip(a,b)]
    z=[ca(cm(i,l),sc(cm(s,t),c(-1))) for i,l,s,t in zip(a,e,b,f)]
    K=[cm(kernel(6,i),kernel(2,i)) for i in range(16)]
    Kw=[ca(*(cm(K[(i-j)%16],v) for j,v in enumerate(w))) for i in range(16)]
    d0=dot(w,w)[0]
    w2=[cm(i,l) for i,l in zip(f,e)]
    ov=dot(w,w2)
    rho=div(dot([ov],[ov])[0],d0)
    def projection(x,y,o):
        z=[sc(i,dot([l],[l])[0]) for i,l in zip(x,y)]
        h=[ca(*(cm(kernel(o,i-j),l) for j,l in enumerate(z))) for i in range(16)]
        return div(dot(h,h)[0],d0)
    H=add(projection(a,b,6),projection(b,a,2),scale(d0,-2))
    def second(i,j):
        ov=dot(w,[cm(x,y) for x,y in zip(i,j)])
        return div(dot([ov],[ov])[0],d0)
    L2=add(second(f,b),second(a,e))
    return m,k,d0,H,L2,add(div(dot(w,Kw)[0],d0),neg(d0),neg(H)),rho
def sub(x,y):return add(x,neg(y))
def sq(x):return mul(x,x)
def clip(x):return max(0,x[0]),max(0,x[1])
def score(d,J,C):
    B=div(c(1),add(c(1),scale(d,2,3)))
    A=scale(add(div(c(1),sub(c(1),d)),div(c(1),sub(c(1),scale(d,4,9))),scale(B,1,12)),12,25)
    return add(mul(B,J),mul(sub(A,B),sq(C)))

m,k,d0,H,_,N,_=data(1,c(1),c(1))
D=c(1375,3072)
delta=c(32,100000)
def check(lo,hi,j,l,depth):
    R=c(lo,10**6)[0],c(hi,10**6)[1]
    v=sub(c(1),R)
    wm=sq(sub(c(1),root(v)))
    w=scale(wm,j,1024)[0],scale(wm,l,1024)[1]
    t=add(R,w)
    gap=root(clip(sub(sq(t),scale(w,4))))
    C=scale(add(gap,scale(mul(k,add(t,gap)),1,2)),1,2)
    a=sub(c(1),k)
    J=add(c(1),neg(mul(a,t)),scale(mul(sq(a),sub(sq(t),scale(w,2))),1,2))
    d=sq(clip(sub(root(mul(d0,v)),add(root(mul(H,clip(sub(R,w)))),root(mul(N,w))))))
    if max(mul(m,score(z,J,C))[1] for z in ((d[0],)*2,D))*10**6<685049*S:
        stats[0]+=1
        return
    low=sq(clip(sub(root(t),root(delta))))[0]
    bound=sub((low,low),scale(sq((low,low)),1,2))
    if scale(mul(m,sq(C)),3)[1]<scale(bound,92,1000)[0]:
        stats[1]+=1
        return
    assert depth>0,(lo,hi,j,l)
    mid=(lo+hi)//2
    half=(j+l)//2
    for x,y in [(lo,mid),(mid,hi)]:
        for b,e in [(j,half),(half,l)]:check(x,y,b,e,depth-1)
stats=[0,0]
for i in range(4,96):
    check(i*1000,(i+1)*1000,0,1024,10)
print('exclusions by singular and ET anchors',stats)
D=F(1375,3072)
assert 1+2*(F(6,25)+F(4,25)*D)*(1/(1-D)+1/(1-F(4,9)*D))+F(1,25)<3
assert F(4,1000)+(1-F(9979,10000))**2<F(401,100000)
assert F(9979,10000)**2<F(996,1000)
assert F(64,1000)**2>F(401,100000) and F(18,1000)**2>F(32,100000)
assert F(82,1000)**2<F(7,1000)
assert 3*(F(27,1000)+F(73,100)*F(84,1000))**2<F(92,1000)*(1-F(7,2000))
assert 3*(F(39,1000)+F(37,100)*F(78,1000))**2<F(15,1000)*(1-F(6,2000))
cap=F(32,75)*F(68505,100000)+F(16,9)*F(164015,1000000)
print('center cap',cap)
