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
    w=[cm(i,j) for i,j in zip(f,g)]
    gramW=[[cm(kernel(6,i-j),kernel(2,i-j)) for i in range(16)] for j in range(16)]
    norm=dot(w,mv(gramW,w))[0]
    print("normal bound",root(diff(norm,mul(d,d))))
    print("action",dot(raw(K,g),raw(K,g))[0],dot(raw(L,f),raw(L,f))[0])
    return (low[0],cap[1]),d,mag(amp),local,norm,add(dot(raw(K,g),raw(K,g))[0],dot(raw(L,f),raw(L,f))[0])
same=witness(c(1),c(1))
mixed=witness(c(3,5),c(-2,5))
print(same[0],mixed[0])
def sq(x):return mul(x,x)
trace=add(scale(same[0],32,75),scale(mixed[0],16,9))
assert trace[0]>578815254761119689*S//10**18 and trace[1]<578815254761119691*S//10**18
print('physical trace times',S,trace)
_,d,a,v,_,_=same
print('d, amplitude squared, local times',S,d,a,v)
def gram(k,j):return scale(cos[k*j%16],1,256)
def prod(V,W):return add(*(gram(i-j,1) for i in V for j in W))
V,W=range(6),range(2)
det=mul(diff(c(25,64),prod(V,V)),diff(c(49,64),prod(W,W)))
tr=scale(add(c(35,64),prod(V,W)),2)
total=c(0)
weighted=c(0)
for record,T in [(same,tr),(mixed,add(scale(L0:=c(35,64),13,25),scale(prod(V,W),-12,25)))]:
    pad=(-S//10000,S//10000)
    a,d=[add(i,pad) for i in (record[2],record[1])]
    m=eig(T,det if record is same else scale(det,36,625))
    n=diff(T,m)
    delta=div(diff(m,a),diff(m,n))
    assert delta[1]<S//50
    denom=add(div(root(m),diff(c(2),delta)),scale(root(n),1,2))
    lower=div(mul(diff(m,n),diff(root(m),root(a))),denom)
    residual=diff(scale(diff(m,a),2),lower)
    t=scale(diff(c(1),d),4,25)
    z=add(t,c(1,5))
    u=diff(c(2,5),t)
    A=add(div(c(4,25),t),div(c(9,25),z),div(c(1,50),u))
    cost=add(root(div(diff(T,a),a)),div(c(3,25),u),mul(div(residual,a),add(c(1),scale(mul(A,u),2))))
    print('cost times',S,cost,'residual',residual)
    assert cost[1]<996*S//1000 and residual[1]<35*S//10000
    assert div(scale(a,2),u)[0]>S
    l=diff(a,add(record[3],pad))  # physical factor applied once below
    for F0 in ([c(4,25),c(16,225)] if record is same else [c(4,9)]):
        coef=mul(F0,add(scale(mul(l,diff(div(c(2,5),t),div(c(3,5),z))),4),
            scale(add(div(scale(a,6),sq(u)),div(scale(l,8),u)),1,10)))
        assert l[0]>0 and 0<t[0] and coef[1]<2*S
    M=record[0]
    b2=diff(T,a)
    slack=add(M,neg(root(mul(a,b2))),neg(residual),neg(scale(mul(M,diff(c(3,4),d)),2,3)),neg(div(scale(mul(residual,b2),2),diff(M,b2))))
    print('slack',slack)
    assert M[0]>b2[1] and slack[0]>(67*S//1000 if record is same else 27*S//10000)

    if record is same:
        assert add(record[4],c(4,10**5))[1]-sq(d)[0]<sq(c(245,1000))[0]
        distance=div(add(scale(m,2),neg(record[5]),c(4,10**5)),diff(m,n))
        assert distance[1]<S*32//100000
        slack2=add(slack,scale(mul(M,diff(c(505,1000),d)),2,3))
        print('distance and improved slack',distance,slack2)
        assert slack2[0]>92*S//1000
    else:
        assert add(record[4],c(4,10**5))[1]-sq(d)[0]<sq(c(225,1000))[0]
        residual=add(record[5],c(4,10**5),scale(a,-2))
        slack=add(M,neg(root(mul(a,b2))),neg(residual),neg(scale(M,15,100)),neg(div(scale(mul(residual,b2),2),diff(M,b2))))
        print('mixed residual and improved slack',residual,slack)
        assert slack[0]>15*S//1000 and residual[1]<15*S//10000
    if record is same:
        assert residual[1]<sq(c(27,1000))[0]
        assert add(root(a),root(b2))[1]<146*S//100
    else:
        assert residual[1]<sq(c(39,1000))[0]
        assert add(root(a),root(b2))[1]<74*S//100
    if record is same:
        assert root(a)[0]>942*S//1000 and root(a)[1]<944*S//1000
        assert add(root(b2),div(residual,root(a)))[1]<508*S//1000
        assert m[1]<889311*S//10**6 and root(div(n,m))[1]<537*S//1000
        assert scale(add(root(m),root(n)),1,2)[1]<725*S//1000
    penalty=diff(c(92,1000) if record is same else c(15,1000),scale(residual,3))
    for factor,weight in ([(c(4,25),4),(c(16,225),9)] if record is same else [(c(4,9),12)]):
        s=mul(factor,a)
        L=mul(factor,diff(a,add(record[3],pad)))
        i=div(scale(s,2),u)
        base=scale(mul(sq(L),add(div(c(1),t),div(c(1),z))),4)
        rad=add(base,scale(div(diff(sq(diff(scale(L,2),div(s,u))),div(mul(L,s),u)),u),2))
        tan=add(base,div(diff(scale(sq(L),8),mul(i,L)),u))
        alpha=add(scale(mul(L,diff(div(c(2,5),t),div(c(3,5),z))),4),
                  scale(diff(div(scale(s,6),sq(u)),div(scale(L,8),u)),1,10))
        assert diff(alpha,scale(div(s,sq(u)),2,5))[0]>0
        gain=div(mul(sq(alpha),mul(u,residual)),scale(penalty,2))
        tilt=scale(i,7,25)
        J=add(tuple(map(max,rad,tan)),gain)
        K=add(tuple(map(max,diff(rad,tilt),add(tan,tilt))),gain)
        total=add(total,scale(J,weight,25))
        weighted=add(weighted,scale(K,weight,25))
        print('row weight, radial, transverse, gain upper millionths',weight,*[1+b*10**6//S for _,b in (rad,tan,gain)])
print('upper coefficients millionths',1+total[1]*10**6//S,1+weighted[1]*10**6//S)
assert total[1]<353*S//1000 and weighted[1]<237*S//1000
# The unscaled local difference is required for the inherited EY slope check.
for d0,aa,loc,fac in [(same[1],same[2],same[3],c(4,25)),(mixed[1],mixed[2],mixed[3],c(4,9))]:
    d=add(d0,pad)
    t=scale(diff(c(1),d),4,25)
    z=add(t,c(1,5))
    u=diff(c(2,5),t)
    l=diff(add(aa,pad),add(loc,pad))
    coef=mul(fac,add(scale(mul(l,diff(div(c(2,5),t),div(c(3,5),z))),4),
            scale(add(div(scale(add(aa,pad),6),sq(u)),div(scale(l,8),u)),1,10)))
    print('corrected EY coefficient ceiling thousandths',1+coef[1]*1000//S)
    assert coef[1]<2*S
I0=F(578816,10**6)
beta=F(7,25)
v=F(1,24)
risk=(2+beta*v)**2/(I0+(beta*I0+F(3,5))*v+(F(320,3)+4*beta+beta**2*v)/5000)
assert risk>F(6387,1000)
print('conditional finite bound',risk)
