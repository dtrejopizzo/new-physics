from itertools import product
from fractions import Fraction as F
words=list(product(range(2),repeat=4))
for d,x in product(words,repeat=2):
    c=[1-F(d[j]+d[j+1],2) for j in (0,2)]
    sums=[0]*4
    for a,b in product(range(2),repeat=2):
        y=[x[i] | d[i^(a if i<2 else b)] for i in range(4)]
        u,v=y[0]-y[1],y[2]-y[3]
        sums=[s+t for s,t in zip(sums,(u,v,u*v,y[1]*y[3]))]
        assert (u*v)**2 <= (x[0]+x[1]+(d[0]!=d[1]))*(x[2]+x[3]+(d[2]!=d[3]))
    h,k=c[0]*(x[0]-x[1]),c[1]*(x[2]-x[3])
    assert sums==[4*h,4*k,4*h*k,4*(1-c[0]+c[0]*x[1])*(1-c[1]+c[1]*x[3])]
print("mask-word pairs",256,"routed records",1024)
assert sum((a!=b and c!=d) for a,b,c,d in words)==4
assert sum((2-a-b)*(2-c-d) for a,b,c,d in words)==16
counts={out:sum(tuple(i|0 for i in d)==out for d in words) for out in words}
print("minimum success cell factor",F(min(counts.values()),16*4*16))
