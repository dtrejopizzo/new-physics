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
def info(p,d):
    if not p:assert not d
    return d*d/p if p else F(0)
def hull(points):
    h=[]
    for c,v in sorted(points,key=lambda t:(t[0],-t[1])):
        if h and (c==h[-1][0] or v<=h[-1][1]):continue
        while len(h)>=2:
            a,b=h[-2]
            e,f=h[-1]
            if (f-b)*(c-e)>(v-f)*(e-a):break
            h.pop()
        h.append((c,v))
    return h
@lru_cache(None)
def tree(mask,x):
    p,d=stat(mask,x)
    pts=[(F(0),info(p,d))]
    if p and mask!=255:
        for i in range(8):
            bit=1<<i
            if not mask&bit:
                for a,b in tree(mask|bit,x):
                    for c,e in tree(mask|bit,x|bit):
                        pts.append((p+a+c,b+e))
    return hull(pts)
def fixed(mask):
    return sum(info(*stat(mask,x)) for x in range(256) if x&mask==x)
vals=[max(fixed(m) for m in range(256) if bin(m).count('1')==k) for k in range(9)]
full=vals[-1]
assert full==F(8000000,31481)
front=tree(0,0)
assert front[-1][1]==full
print('fixed probes, information fraction')
for k,v in enumerate(vals):print(k,v/full)
print('fixed hull',*[c for c,v in hull(list(enumerate(vals)))])
print('adaptive cost and information fraction')
for c,v in front:print(c,v/full)
def partial(k):
    mask=4**k-1
    return sum(stat(mask,x)[0] for x in range(mask+1)
               if all(((x>>(2*i))&3) in (1,2) for i in range(k)))
cost=2*sum(partial(i) for i in range(4))
assert cost==F(63169,20000)
assert front==[(0,0),(cost,full)]
assert [c for c,v in hull(list(enumerate(vals)))]==[0,8]
assert [c for c,v in hull(list(enumerate(vals))[4:])]==[4,8]
print('pass masses',*(str(partial(i)) for i in range(5)))
print('at 6 probes, best fixed vs full, mixture 4/8 vs full')
print(vals[6]/full,(vals[4]+full)/(2*full))
assert (vals[4]+full)/2>6*vals[6]
q=F(101,100)
mg=sum((partial(i)-partial(i+1))*q**(2*i+2) for i in range(3))+partial(3)*q**8
# Avoid huge exponents by certifying a 1000-copy factor.
assert (mg**5/q**16)**200<F(4,5)
assert F(4,5)**100<F(1,10**9)
