from itertools import combinations,product
from fractions import Fraction as F
# Physical indices 0..2 head, 3..4 tail, 5..6 register.
n=7
pairs=list(combinations(range(n),2))
def wedge(i,j):
    return 0 if i==j else (1 if i<j else -1)
def entry(a,b,c,d,i,j,u,v):
    return ((i,j)==tuple(sorted((a,b))))*((u,v)==tuple(sorted((c,d))))*wedge(a,b)*wedge(c,d)
count=0
for i,j in combinations(range(3),2):
    k=3-i-j
    for a,b in product(range(n),repeat=2):
        for r in (5,6):
            for u,v in pairs:
                # J(Cij tensor |a><b|)J* on the complementary column
                assert entry(i,a,j,b,u,v,k,r)+entry(j,a,i,b,u,v,k,r)==0
                count+=1
    for s,t in product((-1,1),repeat=2):
        w=(s,t,s*t)
        assert w[i]*w[j]*w[i]==w[j] and w[i]*w[j]*w[k]==1
print(count,'incident tests')
for d in (8,16,32):
    t=F(1,d**10)
    eta=d*t
    assert d*eta**2*(eta+t)/t**2==F(d+1,d**7)
    print(d,eta/t,d*eta**2*(eta+t)/t**2)
