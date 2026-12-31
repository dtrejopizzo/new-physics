from fractions import Fraction as F
from itertools import combinations,product
from functools import lru_cache
from math import prod
words=list(map(frozenset,combinations(range(4),2)))
AB=words[0],words[-1]
P=[F(0)]*256
for w,j,a in product(words[1:-1],words,AB):
    p=[F(1,10)*(i in j)+F(89,100)*(i in w) for i in range(4)]
    for bits in product((0,1),repeat=4):
        mass=prod(p[i] if bits[i] else 1-p[i] for i in range(4))/(32 if j in AB else 64)
        opts=[((0,),(1,2),(3,))[bits[i]+(i in a)] for i in range(4)]
        for y in product(*opts):
            P[sum(v<<(2*i) for i,v in enumerate(y))]+=mass/prod(map(len,opts))
D=[F(prod(((x>>(2*i))&1)-((x>>(2*i+1))&1) for i in range(4)),16) for x in range(256)]
assert sum(P)==1 and sum(D)==0 and min(P)>=0
@lru_cache(None)
def stat(mask,x):
    if mask==255:return P[x],D[x]
    bit=(255-mask)&(mask-255)
    a,b=stat(mask|bit,x)
    c,d=stat(mask|bit,x|bit)
    return a+c,b+d
base=P[:]
def thin(p,eta):
    p=p[:]
    for j in range(8):
        bit=1<<j
        for x in range(256):
            if x&bit:
                p[x-bit]+=(1-eta)*p[x]
                p[x]*=eta
    return p
def valid(x):return D[x]!=0
@lru_cache(None)
def dp(mask,x,joint):
    p,d=stat(mask,x)
    if not p or mask==255:return F(0)
    rest=[1<<i for i in range(8) if not mask&(1<<i)]
    if joint:
        if not any(P[x|bit] for bit in rest):return F(0)
    elif not any(valid(y) and y&mask==x for y in range(256)):
        return F(0)
    return p+min(dp(mask|i,x,joint)+dp(mask|i,x|i,joint) for i in rest)
def partial(k):
    mask=4**k-1
    return sum(stat(mask,x)[0] for x in range(mask+1)
               if all(((x>>(2*i))&3) in (1,2) for i in range(k)))
def policy(mask,x):
    if not dp(mask,x,False):return {}
    i=min((1<<j for j in range(8) if not mask&(1<<j)),key=lambda i:dp(mask|i,x,False)+dp(mask|i,x|i,False))
    return {(mask,x):i,**policy(mask|i,x),**policy(mask|i,x|i)}
P=thin(base,F(9,10))
stat.cache_clear()
dp.cache_clear()
steps=policy(0,0)
def depth(y):
    mask=x=0
    while (mask,x) in steps:
        mask|=steps[mask,x]
        x=y&mask
    return bin(mask).count('1')
depths=list(map(depth,range(256)))
from math import comb
coefs=[F(0)]*9
for mask in range(256):
    j=bin(mask).count('1')
    coefs[j]+=sum(p*depths[y&mask] for y,p in enumerate(base))/comb(8,j)
print('live-mask costs',*coefs)
print('slope',sum(p*D[y] for y,p in enumerate(depths)))
def budget(u):
    return sum(v*comb(8,j)*u**j*(1-u)**(8-j) for j,v in enumerate(coefs))
assert budget(F(9,10))==dp(0,0,False)
assert sum(p*D[y] for y,p in enumerate(depths))==0
print('uniform cost on [0.90,1]',budget(F(9,10)))
r=[sum(base[y]*2**j for y in range(256) if all((y>>(2*i))&3 for i in range(4)) and bin(y).count('1')==4+j) for j in range(3)]
print('coeff',r,'root',steps[0,0],sum(base[y] for y in range(256) if y&steps[0,0]))
# Bernstein weights after restricting eta to [.9,1]
lo=F(9,10)
weights=[sum(comb(8-j,i)*lo**i*(1-lo)**(8-j-i)*coefs[i+j] for i in range(9-j)) for j in range(9)]
assert all(x>=y for x,y in zip(weights,weights[1:]))
assert weights[0]==budget(lo)==F(207420760367,62500000000)
a,b,c=r
H=F(1,400)
def R(x):return a+b*(1-x)+c*(1-x)**2
def bound(x):return 4*R(x)/(H**2*x**4)
m=F(199,400)
assert sum(base[y] for y in range(256) if y&steps[0,0])==m
assert m*F(91,100)<F(1,2)
N=100000
n=N//2
cap=338000
assert F(2,36*N)*(cap-N*weights[0])**2>20
assert F(1,F(27,10)**20)<F(1,10**8)
alpha=F(89,100)
var=1/(4*m*m*N)
L=b+2*c
assert 1/m< F(21,10)
assert b+2*c*F(11,10)<F(94,1000)
L=F(94,1000)
def upper(x,y):
    r=R(x)
    p=x**4*R(y)
    u=n*p
    assert u/8>23
    den=1/u+3/u**2
    # |E[(eta_hat-eta) 1_{K>0}/K]| <= (.5-m x) / (m*n*(1-pmax)) * 3/u + tail
    assert y**4*r<F(2,100)
    cross=(F(1,2)-m*x)/(m*n*F(98,100))*3/u
    second=2*var/u
    v=2*alpha**2/H**2*(r*r*den+2*r*L*cross+(2*r*c+L*L)*second)
    bias=(1-alpha)**2+alpha**2*L**2*var/R(y)**2
    return v+bias+F(1,10**6)
U=max(upper(F(i,10000),F(i+1,10000)) for i in range(9000,10000))
I=H**2*lo**4/R(lo)
v=H/R(lo)
s=F(2,5)
q=F(8,35)
u=F(-3,10)
low=(2+(u-1)*s)**2/((4+u)**2*s+N*I/2*(2+2*(u-1)*s+(1+u*u)*q)/(1-v**2))
assert (2*R(lo)*c+L*L)<F(12,1000)
assert (2*alpha**2/H**2*F(12,1000)*F(121,100)+2)/F(27,10)**23+F(1,10**8)<F(1,10**6)
print('cap, risk upper, lower, ratio upper (last three millionths)')
print(cap,-(-U*10**6//1),int(low*10**6),-(-U/low*10**6//1))
assert U<F(11,100) and U/low<F(132,100)
