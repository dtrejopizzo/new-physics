from fractions import Fraction as F
from collections import Counter
def apply(terms,v):
    out=Counter()
    for word,z in v.items():
        for i,c,up in terms:
            if bool(word & (1<<i))!=up:
                out[word^(1<<i)]+=z*c
    return out
def sub(a,b):
    return Counter({x:a[x]-b[x] for x in set(a)|set(b) if a[x]!=b[x]})
def adj(t):
    return [(i,c,not u) for i,c,u in t]
count=0
for n in range(1,6):
    for p in [F(1,5),F(1,3),F(1,4096)]:
        b=1-2*p
        m=n+2
        B=[(i,F(1,2**(i+1)),False) for i in range(m)]
        T=B[n:]
        A=[(i,1/(n*b*w),False) for i,w,u in B[:n]]
        def K(v):
            return sub(apply(adj(T),apply(A,v)),apply(adj(A),apply(T,v)))
        var=0
        for x in range(2**m):
            v={x:F(1)}
            lhs=sub(apply(B,K(v)),K(apply(B,v)))
            z=lambda i: 1-2*((x>>i)&1)
            zt=sum(w*w*z(i) for i,w,u in T)
            mean=sum(z(i) for i in range(n))/(n*b)
            assert lhs==sub(apply(A,{x:zt}),apply(T,{x:mean}))
            k=bin(x).count('1')
            assert all(bin(y).count('1')==k for y in K(v))
            var+=p**k*(1-p)**(m-k)*(1-mean)**2
            count+=1
        assert var==(1-b*b)/(n*b*b)
print(count,'exchange columns and 15 thermal variances passed')
