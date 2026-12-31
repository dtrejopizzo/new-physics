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
for x,y,goal,imax in [(c(1),c(1),685049,248),(c(3,5),c(-2,5),161171,498)]:
    m,k,d0,H,_,N,_=data(1,x,y)
    print('tangent and normal times',S,H,N)
    best=last=0
    for i in range(imax):
        R=c(i,1000)[0],c(i+1,1000)[1]
        v=sub(c(1),R)
        wmax=sq(sub(c(1),root(v)))
        for j in range(64):
            w=scale(wmax,j,64)[0],scale(wmax,j+1,64)[1]
            t=add(R,w)
            gap=root(clip(sub(sq(t),scale(w,4))))
            C=scale(add(gap,scale(mul(k,add(t,gap)),1,2)),1,2)
            a=sub(c(1),k)
            J=add(c(1),neg(mul(a,t)),scale(mul(sq(a),sub(sq(t),scale(w,2))),1,2))
            tangent=clip(sub(R,w))
            first=root(mul(d0,v))
            normal=root(mul(N,w))
            D=c(1375,3072)
            if mul(m,score(D,J,C))[1]*10**6>=goal*S:
                last=i+1
            best=max(best,mul(m,score(D,J,C))[1])
            for b in range(8):
                # b/16 to (b+1)/16 same-family tangent share
                cc=add(mul(mul(add(c(1),k),tangent),root(c((b+1)*(15-b),256))),scale(mul(k,w),1,2))
                C0=(0,min(cc[1],C[1]))
                d=sq(clip(sub(first,add(root(mul(H,scale(tangent,16-b,16))),normal))))
                if d[0]>D[1]:continue
                val=mul(m,score((d[0],)*2,J,C0))[1]
                best=max(best,val)
                if val*10**6>=goal*S:last=i+1
    print('upper times scale, max deficit thousandths',best,last)
    assert best*10**6<(687453 if imax==248 else 164015)*S
    assert last<=(96 if imax==248 else 422)
print('combined upper',F(32,75)*F(687453,10**6)+F(16,9)*F(164015,10**6))
