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
assert len(cos)==16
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
    return score(same,mixed)
def best(V):
    a=[fourier(V,d) for d in range(1,9)]
    return tuple(map(max,zip(*a)))
def check(x,k):assert k*S<=10**6*x[0]<=10**6*x[1]<(k+1)*S
A=best(range(6))
Z=best((0,4,5,11,13,14))
check(A,563959)
check(Z,492833)
assert fourier(range(6),1)[0]>max(fourier(range(6),d)[1] for d in range(2,9))
allA=[best(V) for V in combinations(range(16),6) if sum(i%2 for i in V)==3]
assert len(allA)==3136
check(tuple(map(max,zip(*allA))),563959)
check(tuple(map(min,zip(*allA))),492833)
B=score(c(1),eig(c(419,1600),c(27,2500)))
check(B,600787)
adjD=mul(L,add(L,c(-3,64)))
adj=score(eig(scale(L,2),adjD),eig(scale(L,13,25),scale(adjD,36,625)))
check(adj,504935)
assert B[0]*1000>1065*max(z[1] for z in allA)
print('3136 choices x 8 separations. Enclosure endpoints divided by',S)
print('original',A,'spread',Z,'paired',B,'adjacent',adj)
w=F(3,10)
R=F(3,7)
assert R**2>2*w*w
v=2*w*w*(F(1,3)-F(2,10))
assert v<F(31,200)**2
infl=1+F(31,600)+v*(F(7,9)+2*R/9)/(1-R/3-2*R**2/3)
den=F(493,1000)*infl+20/(5000*w*w)
assert den<F(97,100)*F(600787,10**6)
print('spread finite-risk ratio upper',den/F(600787,10**6))
