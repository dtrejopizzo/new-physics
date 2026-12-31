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
def size(x):return bin(x).count("1")
eta=F(9,10)
p=thin(base,eta)
def derivative(x):
    return sum(base[y]*eta**size(x)*(1-eta)**(size(y)-size(x))*
               (size(x)/eta-(size(y)-size(x))/(1-eta))
               for y in range(256) if x&y==x)
g=list(map(derivative,range(256)))
assert sum(g)==0
gaps=[abs(g[x]/p[x]-g[x|i]/p[x|i]) for x in range(256) for i in (1<<j for j in range(8))
      if not x&i and p[x|i]]
print('minimum nested slope gap',min(gaps))
assert min(gaps)>0
rate=[sum(base[y] for y in range(256) if x&y==x and size(y)==size(x)+1) for x in range(256)]
def optimum(mode):
    global P
    P=p if mode==2 else base
    stat.cache_clear()
    def label(x):
        if mode==2:return x if p[x] else None
        if base[x]:return D[x]/base[x]
        return 'rare' if mode and rate[x] else None
    @lru_cache(None)
    def solve(mask,x):
        mass=stat(mask,x)[0]
        if not mass:return F(0)
        labels={label(y) for y in range(256) if y&mask==x}-{None}
        if len(labels)<=1:return F(0)
        return mass+min(solve(mask|i,x)+solve(mask|i,x|i) for i in (1<<j for j in range(8)) if not mask&i)
    return solve(0,0)
values=[optimum(i) for i in range(3)]
print('regular, rare, joint',*values)
assert values==[F(63169,20000),F(62779847,12800000),F(492025655395673,64000000000000)]
