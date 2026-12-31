from fractions import Fraction as F
from itertools import product
def bits(x):return bin(x).count('1')
def act(x,i,create=False):
    if (x>>i)&1==create:return x,0
    return x^(1<<i),(-1)**bits(x%(1<<i))
W={a+16*b:F(2**(bits(a)+bits(b)+(bits(a)==2)+(bits(b)==2)),625)
   for a,b in product([0,1,2,4,8,3,12],repeat=2)}
assert sum(W.values())==1
def key(a,b):return min(a,b),max(a,b)
def add(d,k,v):
    if v:d[k]=d.get(k,0)+v
def D(x,y,indices):
    d={}
    for i in indices:
        z,t=act(x,i)
        add(d,key(y,z),t)
        z,t=act(y,i,True)
        add(d,key(z,x),-t)
    return d
def edge(i,j):
    # donor removes i with coefficient -lambda, recipient annihilator j
    d={}
    for x,p in W.items():
        z,t=act(x,i)
        if not t:continue
        a=i//4*4
        f={z:-F(2,3)*t}
        for k,l in product([a,a+2],repeat=2):
            y,s=act(z,k)
            y,r=act(y,l,True)
            add(f,y,F(5,6)*t*s*r*(1 if k==l else -1))
        for y,c in f.items():
            for h,b in D(x,y,[j]).items():add(d,h,p*c*b)
    return d
def ax(d,e,t):
    for k,v in e.items():add(d,k,t*v)
    return {k:v for k,v in d.items() if v}
def dot(d,e):
    return sum((v*e.get((x,y),0)/(W.get(x,0)+W.get(y,0)) for (x,y),v in d.items()),F(0))
def audit(sign):
    d=ax(edge(1,5),edge(5,1),sign)
    rows={}
    for a in [0,4]:
        for x in W:
            for y in range(256):
                if bits(y)!=bits(x)-1:continue
                r=D(x,y,[a,a+2])
                if any(i==j for i,j in r):continue
                if r:rows[a,x,y]=r
    keys=set(d)
    while True:
        n=len(keys)
        for r in rows.values():
            if keys.intersection(r): keys.update(r)
        if len(keys)==n:break
    basis=[]
    for k,r in rows.items():
        if not keys.intersection(r):continue
        w={k:F(1)}
        for b,c in basis:
            t=-dot(r,b)/dot(b,b)
            r=ax(r,b,t)
            w=ax(w,c,t)
        if r:basis.append((r,w))
    print('start',dot(d,d)/2,len(keys),len(basis))
    f={}
    for b,c in basis:
        t=-dot(d,b)/dot(b,b)
        d=ax(d,b,t)
        f=ax(f,c,t)
    def changes(x,y):
        return tuple(((y>>k)&1)-((x>>k)&1) for k in (1,3,5,7))
    for a,x,y in f:
        assert changes(x,y) in [(-1,0,1,0),(1,0,-1,0)]
    assert dot(d,d)==F(52,75)
    norm=sum(t*t/W[x] for (a,x,y),t in f.items())
    print(sign,dot(d,d)/2,len(f),norm)
    return d,f
d,f=audit(1)
e,h=audit(-1)
print(dot(d,e),sum(t*h.get((a,x,y),0)/W[x] for (a,x,y),t in f.items()))
assert not dot(d,e)
assert sum(t*t/W[x] for (a,x,y),t in f.items())==F(1331,5625)
assert sum(t*t/W[x] for (a,x,y),t in h.items())==F(1519,5625)
assert sum(t*h.get((a,x,y),0)/W[x] for (a,x,y),t in f.items())==F(16,225)
assert F(1519,5625)+F(16,225)<F(7,20)
assert F(589,1000)**2>F(26,75)
assert F(17,5)**2>64*F(7,40)
assert (F(589,1000)+F(17,5)/199)**2+16*F(4,15)/200 < F(39,100)
assert F(4,15)**2/F(39,100)-F(43,25)*F(8,25)/9/199>F(8,45)
print('uniform small-y comparison OK')
