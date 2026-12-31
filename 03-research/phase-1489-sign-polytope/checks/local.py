from fractions import Fraction as F
k=F(25,199)
def score(p):
    assert sum(p)==1 and min(p)>=0
    D=sum(q*(q-F(1,2))/(1-k+2*k*q) for q in p)
    R=F(1,2)+sum(q*q/(1-k+2*k*q) for q in p)
    assert R==1+(1-k)*D
    return D
for s in map(F,['0','.600122','.600124','1']):
    D=score([(1+3*s)/4]+[(1-s)/4]*3)
    assert (D>0)==(s>F('.600122')) and D
    print(s,D)
assert score([F(11,20),F(9,20),0,0])>0
from itertools import product
words=[(1,b,a,-a*b) for a,b in product([1,-1],repeat=2)]
for i,(x,y,z,w) in enumerate(words):
    for j,(X,Y,Z,W) in enumerate(words):
        assert x*X+y*Y+z*Z+w*W==4*(i==j)
        assert -x*W-w*X+y*Z+z*Y==4*y*z*(i==j)
        assert tuple(v*u for v,u in zip(words[i],(1,Y,Z,-W)))==words[i^j]
def paired(p):
    def val(d):
        return sum((p[j]-p[j^d])**2/(1-k+2*k*(p[j]+p[j^d])) for j in range(4))
    r=max(map(val,[1,2,3]))
    gain=(1-k)*score(p)
    bound=1+2*gain-min(gain,4*min(p)**2/(1+k))
    assert 1+gain<=r<=bound
    print('single paired upper',1+gain,r,bound)
    return r
for i in range(4):
    for j in range(i+1,4):
        for q in (F(1),F(1,2),F(11,20)):
            p=[q*(t==i)+(1-q)*(t==j) for t in range(4)]
            assert paired(p)==1+2*(1-k)*score(p)
s=F(9,10)
p=[(1+3*s)/4]+[(1-s)/4]*3
assert paired(p)==2*s*s/(1+k*s)>1+(1-k)*score(p)
