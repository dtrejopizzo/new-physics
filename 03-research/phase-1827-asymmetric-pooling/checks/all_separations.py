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
    return m,k,div(dot(w,Kw)[0],d0),d0,scale(dot(z,z)[0],1,4)
def sq(x):return mul(x,x)
def cap(d,e,D):
    return sq(div(add(root(mul(d,e)),root(mul(add(D,neg(d)),add(D,neg(e))))),D))[1]
def bound(k,eff,d0,E,N):
    D=c(5,8)
    best=0
    for i in range(N):
        d=(5*S*i//(8*N),-(-5*S*(i+1)//(8*N)))
        B=div(c(1),add(c(1),scale(d,2,3)))
        A=scale(add(div(c(1),add(c(1),neg(d))),div(c(1),add(c(1),scale(d,-4,9))),scale(B,1,12)),12,25)
        U=min(S,cap(d,E,D)) if d[0]>E[1] else S
        V=min(S,cap(d,d0,eff)) if d[1]<d0[0] else S
        for u,v in [(0,0),(U,0),(0,V),(U,min(V,S-U)),(min(U,S-V),V)]:
            rest=S-u-v
            h=mul(add(c(1),neg(k)),(S-v,S-v))
            s=add(c(1),neg(h),scale(sq(h),1,2))
            for null in (False,True):
                r=scale(add(c(1),k),u,2*S)
                if null:
                    C=add(r,c(rest,2*S))
                    J=add(s,neg(scale(sq(k),rest,2*S)))
                else:
                    C=add(r,scale(add(c(1),neg(k)),rest,2*S))
                    J=s
                val=add(mul(B,J),mul(add(A,neg(B)),sq(C)))
                best=max(best,val[1])
    return best,best
B=F(118861214,129833825)
for j in range(1,8):
    T=c(0)
    for x,y,factor in [(c(1),c(1),c(16,25)),(c(3,5),c(-2,5),c(8,3))]:
        m,k,eff,d0,E=data(j,x,y)
        T=add(T,mul(factor,mul(m,bound(k,eff,d0,E,4096 if j==1 else 512))))
    print(j,'trace upper in millionths',-(-T[1]*10**6//S))
    assert F(T[1],S)<F(90945,100000)<B
assert F(1813,2000)<F(90945,100000)
