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
def sub(x,y):return add(x,neg(y))
def sq(x):return mul(x,x)
def point(x):return x,x
one=c(1)
def cost(d):
    return sub(scale(mul(add(one,scale(d,2,3)),add(div(one,sub(one,d)),div(one,sub(one,scale(d,4,9))))),12,25),c(24,25))
M=c(161171,10**6)
D=c(448,1000)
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
for i in range(1705):charges.append(max(charges[-1] if charges else 0,charge(i)))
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
    assert depth<12,(i,j,k,l,(room[0]-loss[1]-price)*10**6//S)
    for a1,a2 in ((i,(i+j)//2),((i+j)//2,j)):
        for b1,b2 in ((k,(k+l)//2),((k+l)//2,l)):
            cover(a1,a2,b1,b2,depth+1)
for i in range(6,720,6):cover(i*1000,(i+6)*1000,0,4096,0)
print('charge bins',len(charges),'accepted rectangles by depth',stats,'total',sum(stats))
