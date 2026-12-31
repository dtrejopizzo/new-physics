from fractions import Fraction as F
from itertools import combinations,product
from math import prod
pairs=list(map(frozenset,combinations(range(4),2)))
J=[F(1,4) if i in (0,5) else F(1,8) for i in range(6)]
t,b,eta=F(1,10),F(4,5),F(9,10)
w=[F(1,4),F(1,5),F(1,20),F(1,20),F(1,5),F(1,4)]
# Use the smaller bath coefficient to generate a physical rescaled partner.
def law(T,B,W,z,control=False):
    ans=[F(0)]*256
    for j,h in product(range(6),repeat=2):
        a=pairs[j]
        if control:a=frozenset((0,2,1,3)[i] for i in a)
        p=[T*(i in a)+B*(i in pairs[h]) for i in range(4)]
        for bits in product((0,1),repeat=4):
            mass=J[j]*W[h]*prod(p[i] if bits[i] else 1-p[i] for i in range(4))
            for C in (pairs[0],pairs[5]):
                opts=[((0,),(1,2),(3,))[bits[i]+(i in C)] for i in range(4)]
                for y in product(*opts):
                    ans[sum(u<<(2*i) for i,u in enumerate(y))]+=mass/(2*prod(map(len,opts)))
    if not control:
        for x in range(256):
            sign=prod(((x>>(2*i))&1)-((x>>(2*i+1))&1) for i in range(4))
            ans[x]+=T*T*z*sign/64
    for i in range(8):
        k=1<<i
        for x in range(256):
            if x&k:
                ans[x-k]+=(1-eta)*ans[x]
                ans[x]*=eta
    assert min(ans)>=0 and sum(ans)==1
    return ans
V=[a+(t/b)**2*(x-a) for x,a in zip(w,J)]
def moment(L):
    return sum(p*sum((x>>i)&1 for i in (0,1))*sum((x>>i)&1 for i in (2,3)) for x,p in enumerate(L))
for T,B,W,z in [(b,t,w,(t/b)**2),(t,b,V,F(1))]:
    L=law(T,B,W,z)
    U=law(T,B,W,z,True)
    assert 8*(moment(L)-moment(U))==eta**2*T**2
    print('source, normalized moment contrast, disk',T,8*(moment(L)-moment(U)),z)
    if T==b:first=L
    else:assert L==first
print('two-point risk floor',(1-(t/b)**2)**2/4)
W=J[:]
W[0]+=F(1,10)
W[5]-=F(1,10)
weights=[sum(x for x,a in zip(W,pairs) if i in a) for i in range(4)]
V=[a+(t/b)**2*(x-a)+t*(b-t)/(2*b*b)*(sum(weights[i] for i in pair)-1)
   for x,a,pair in zip(W,J,pairs)]
assert min(V)>=0 and sum(V)==1
assert law(b,t,W,(t/b)**2)==law(t,b,V,F(1))
print('imbalanced original and partner 12 weights',W[0],V[0])
