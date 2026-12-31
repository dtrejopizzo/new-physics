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
    return m,k,div(dot(w,Kw)[0],d0),d0,scale(dot(z,z)[0],1,4),rho,add(L,root(mul(dot([v],[v])[0],dot([g],[g])[0])))
def sq(x):return mul(x,x)
def cap(d,e,D):
    return sq(div(add(root(mul(d,e)),root(mul(add(D,neg(d)),add(D,neg(e))))),D))[1]
def absolute(x):return (0,max(-x[0],x[1]))
def bound(m,k,eff,d0,E,rho,capQ,N,equal):
    m0=scale(m,equal**2,25) if equal else m
    qfac=c(equal**2,9) if equal else c(2,3)
    h2=scale(m0,4,9)
    base=scale(m0,100,27) # 2p/q^3
    gap=root(add(eff,neg(d0),neg(rho)))
    D=c(5,8)
    ans=[]
    for i in range(N):
        d=(5*S*i//(8*N),-(-5*S*(i+1)//(8*N)))
        B=div(c(1),add(c(1),scale(d,2,3)))
        A=scale(add(div(c(1),add(c(1),neg(d))),div(c(1),add(c(1),scale(d,-4,9))),scale(B,1,12)),12,25)
        U=min(S,cap(d,E,D)) if d[0]>E[1] else S
        V=min(S,cap(d,d0,eff)) if d[1]<d0[0] else S
        lo=0
        hi=V
        for _ in range(16):
            mid=(lo+hi)//2
            x=(mid,mid)
            lhs=root(mul(d0,x))
            rhs=add(root(d),mul(root(rho),add(c(1),neg(root(x)))),mul(gap,root(add(c(1),neg(x)))))
            if lhs[0]>rhs[1]:hi=mid
            else:lo=mid
        V=hi
        for j in range(401):
            v=j*S//400
            if v>V:break
            upper=min(V,(j+1)*S//400)
            rest=S-v
            h=scale(add(c(1),neg(k)),S-upper,S)
            J=add(c(1),neg(h),scale(sq(h),1,2))
            excess=add(root(mul(d0,(v,v))),neg(root(d)),neg(mul(gap,root((rest,rest)))))
            low=div(sq(c(max(0,excess[0]),S)),rho)[0]
            if low>rest:continue
            r=min(U,rest-low)
            for null in (0,rest-low-r):
                C=add(scale(add(c(1),k),r,2*S),c(null,2*S),scale(add(c(1),neg(k)),rest-low-r-null,2*S))
                J0=add(J,neg(scale(sq(k),null,2*S)),neg(scale(add(c(1),neg(sq(k))),low,2*S)))
                val=mul(m,add(mul(B,J0),mul(add(A,neg(B),scale(B,1,100)),sq(C))))[1]
                ans.append((val,i,j))
    return ans
for x,y,goal in [(c(1),c(1),685049),(c(3,5),c(-2,5),161171)]:
    vals=data(1,x,y)
    print("target millionths",goal)
    ans=bound(*vals,384,0)
    near=[row for row in ans if row[0]*1000000>=goal*S]
    print(max(ans),[(min(t),max(t)) for t in zip(*near)])
    assert all(i<=274 and j>=(299 if goal==685049 else 196) for _,i,j in near)

def sub(x,y):return add(x,neg(y))
def sq(x):return mul(x,x)
def point(x):return x,x
one=c(1)
def cost(d):
    return add(c(1,100),sub(scale(mul(add(one,scale(d,2,3)),add(div(one,sub(one,d)),div(one,sub(one,scale(d,4,9))))),12,25),c(24,25)))
M=c(685049,10**6)
D=c(460,1000)
def charge(i):
    u=c(i*1000,10000*725)
    v=scale(u,463,1000)
    J=scale(add(sub(one,v),scale(sq(v),1,2)),889311,10**6)
    h=sq(c(i+1,10000))
    def excluded(d):
        return add(J,mul(h,cost(d)))[1]<mul(M,add(one,scale(d,2,3)))[0]
    if not excluded(D):return mul(h,cost(D))[1]
    if excluded(c(0)):return 0
    lo,hi=0,D[1]
    for _ in range(15):
        mid=(lo+hi)//2
        if excluded(point(mid)):hi=mid
        else:lo=mid
    return mul(h,cost(point(hi)))[1]
charges=[]
for i in range(2201):charges.append(max(charges[-1] if charges else 0,charge(i)))
A=c(942,1000)[0],c(944,1000)[1]
b=c(508,1000)
R=c(73,100000)
g=sub(A,b)
stats=[0]*13
def cover(i,j,k,l,depth):
    t=c(i,10**6)[0],c(j,10**6)[1]
    f=c(k,4096)[0],c(l,4096)[1]
    x=scale(mul(t,add(one,f)),1,2)
    y=scale(mul(t,sub(one,f)),1,2)
    w=mul(x,y)
    v=mul(sub(one,x),sub(one,y))
    def term(x,y):
        return mul(sq(sub(mul(A,y),mul(g,x))),mul(x,sub(one,x)))
    err=add(scale(root(mul(R,add(term(x,y),term(y,x)))),2),scale(mul(R,x),2))
    C=add(root(mul(R,t)),scale(add(mul(A,mul(t,f)),mul(b,t)),1,2))
    price=charges[min(len(charges)-1,C[1]*10000//S)]
    room=add(mul(sub(M,mul(A,b)),t),mul(sub(sq(A),c(685050,10**6)),w))
    loss=add(scale(mul(sq(g),add(sq(x),sq(y))),1,2),scale(root(mul(v,w)),685050*49,15*10**7),err)
    if room[0]>loss[1]+price:
        stats[depth]+=1
        return
    assert depth<8,(i,j,k,l,(room[0]-loss[1]-price)*10**6//S)
    for a1,a2 in ((i,(i+j)//2),((i+j)//2,j)):
        for b1,b2 in ((k,(k+l)//2),((k+l)//2,l)):
            cover(a1,a2,b1,b2,depth+1)
for i in range(6,300,6):cover(i*1000,(i+6)*1000,0,4096,0)
print('charge bins',len(charges),'accepted rectangles by depth',stats,'total',sum(stats))

def sub(x,y):return add(x,neg(y))
def sq(x):return mul(x,x)
def point(x):return x,x
one=c(1)
def cost(d):
    return add(c(1,100),sub(scale(mul(add(one,scale(d,2,3)),add(div(one,sub(one,d)),div(one,sub(one,scale(d,4,9))))),12,25),c(24,25)))
M=c(161171,10**6)
D=c(460,1000)
def charge(i):
    u=c(i*1000,10000*355)
    v=scale(u,453,1000)
    J=scale(add(sub(one,v),scale(sq(v),1,2)),209536,10**6)
    h=sq(c(i+1,10000))
    def excluded(d):
        return add(J,mul(h,cost(d)))[1]<mul(M,add(one,scale(d,2,3)))[0]
    if not excluded(D):return mul(h,cost(D))[1]
    if excluded(c(0)):return 0
    lo,hi=0,D[1]
    for _ in range(15):
        mid=(lo+hi)//2
        if excluded(point(mid)):hi=mid
        else:lo=mid
    return mul(h,cost(point(hi)))[1]
charges=[]
for i in range(2201):charges.append(max(charges[-1] if charges else 0,charge(i)))
A=c(455,1000)[0],c(456,1000)[1]
b=c(258,1000)
R=c(133,100000)
g=sub(A,b)
stats=[0]*13
def cover(i,j,k,l,depth):
    t=c(i,10**6)[0],c(j,10**6)[1]
    f=c(k,4096)[0],c(l,4096)[1]
    x=scale(mul(t,add(one,f)),1,2)
    y=scale(mul(t,sub(one,f)),1,2)
    w=mul(x,y)
    v=mul(sub(one,x),sub(one,y))
    def term(x,y):
        return mul(sq(sub(mul(A,y),mul(g,x))),mul(x,sub(one,x)))
    err=add(scale(root(mul(R,add(term(x,y),term(y,x)))),2),scale(mul(R,x),2))
    C=add(root(mul(R,t)),scale(add(mul(A,mul(t,f)),mul(b,t)),1,2))
    price=charges[min(len(charges)-1,C[1]*10000//S)]
    room=add(mul(sub(M,mul(A,b)),t),mul(sub(sq(A),c(161172,10**6)),w))
    loss=add(scale(mul(sq(g),add(sq(x),sq(y))),1,2),scale(root(mul(v,w)),161172*3,10**7),err)
    if room[0]>loss[1]+price:
        stats[depth]+=1
        return
    assert depth<8,(i,j,k,l,(room[0]-loss[1]-price)*10**6//S)
    for a1,a2 in ((i,(i+j)//2),((i+j)//2,j)):
        for b1,b2 in ((k,(k+l)//2),((k+l)//2,l)):
            cover(a1,a2,b1,b2,depth+1)
for i in range(6,900,6):cover(i*1000,(i+6)*1000,0,4096,0)
print('charge bins',len(charges),'accepted rectangles by depth',stats,'total',sum(stats))
