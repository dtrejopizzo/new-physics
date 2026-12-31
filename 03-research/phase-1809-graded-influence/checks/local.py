from math import factorial
from fractions import Fraction as F
def bits(n):
    return bin(n).count("1")
def sign(a,b):
    return (-1)**sum(bits(b&((1<<j)-1)) for j in range(a.bit_length()) if a>>j&1)
def wedge(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():
            if not i&j:
                c[i|j]=c.get(i|j,0)+sign(i,j)*x*y
    return {k:v for k,v in c.items() if v}
def series(a,log):
    v={0:F(1)}
    out={} if log else v.copy()
    for k in range(1,5):
        v=wedge(v,a)
        for i,x in v.items():
            out[i]=out.get(i,0)+x*(F((-1)**(k-1),k) if log else F(1,factorial(k)))
    return {i:x for i,x in out.items() if x}
def moments(s):
    return {i:F((i*s)%23-11,31) for i in range(1,256) if bits(i)%2==0 and (i*s)%23!=11}
a,b=moments(7),moments(13)
l,r=series(a,True),series(b,True)
delta={i:r.get(i,0)-l.get(i,0) for i in set(l)|set(r)}
assert wedge({0:F(1),**a},series(delta,False))=={0:F(1),**b}
print('formal exterior translation: 128 even masks')
word=3
fresh=2
for m in range(1,9):
    k=2*m
    assert bits(word)==k
    for j in range(k):
        gen=(1<<j)|(1<<(j+k))
        assert sign(gen,(1<<j))==-sign(1<<j,gen)
        for t in range(j):
            other=(1<<t)|(1<<(t+k))
            assert sign(gen,other)==sign(other,gen)
    # dual rotation on a product of k probes, sin=3/5, cos=4/5
    assert sum(F(3,5)**(2*bits(i))*F(4,5)**(2*(k-bits(i))) for i in range(1<<k))==1
    q=(word&-word)|(7<<fresh)
    assert bits(q)==4 and sign(q,word)==-sign(word,q)
    word^=q
    fresh+=3
    print('order',k,'transfer',F(3,5)**k)
budget=F(12,100000)
extra=budget/(2*(1-budget))
joint=F(9750939353,10**12)+4*extra
sep=F(1233849218419,10**12)-4*extra
print('joint upper ppb',-(-joint*10**9//1),'separate lower ppb',int(sep*10**9))
assert joint<F(1,100) and sep>1
