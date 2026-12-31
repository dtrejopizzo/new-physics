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
for percent in (10,30,50,70,90,95,99,9999):
    eta=F(percent,100 if percent<100 else 10000)
    P=thin(base,eta)
    stat.cache_clear()
    dp.cache_clear()
    assert sum(P)==1 and thin(D,eta)==[v*eta**4 for v in D]
    assert all(bool(P[x])==any((x&y)==x and base[y] for y in range(256)) for x in range(256))
    known=dp(0,0,False)
    joint=dp(0,0,True)
    simple=2*sum(partial(i) for i in range(4))
    print(eta,known,joint,simple,partial(4))
def policy(mask,x):
    if not dp(mask,x,True):return {}
    i=min((1<<j for j in range(8) if not mask&(1<<j)),key=lambda i:dp(mask|i,x,True)+dp(mask|i,x|i,True))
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
assert all(x>=y for x,y in zip(coefs,coefs[1:]))
def budget(u):
    return sum(v*comb(8,j)*u**j*(1-u)**(8-j) for j,v in enumerate(coefs))
assert budget(F(9,10))==dp(0,0,True)
assert sum(p*D[y] for y,p in enumerate(depths))==0
print('uniform cost on [0.90,1]',budget(F(9,10)))
for y in range(256):
    if valid(y):
        assert all(P[y^(1<<i)] for i in range(8))
assert any(base[y] and bin(y).count('1')>4 and all((y>>(2*i))&3 for i in range(4)) for y in range(256))
# Minimize endpoint cost subject to the interior support constraint.
support=P[:]
P=base
stat.cache_clear()
@lru_cache(None)
def limit(mask,x):
    p,_=stat(mask,x)
    bits=[1<<i for i in range(8) if not mask&(1<<i)]
    if not p or not any(support[x|i] for i in bits):return F(0)
    return p+min(limit(mask|i,x)+limit(mask|i,x|i) for i in bits)
print('interior-rule endpoint minimum',limit(0,0))
assert limit(0,0)>F(75,10)
