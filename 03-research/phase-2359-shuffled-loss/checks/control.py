from fractions import Fraction as F
from math import comb
def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0
for n in range(13):
    counts=[0]*13
    for mask in range(4096):
        if bin(((1<<n)-1)&~mask).count("1")==6:
            counts[bin(mask).count("1")]+=1
    for d,c in enumerate(counts):
        a=F(choose(12-d,6),comb(12,6))
        b=F(c,comb(12,d))
        assert c==choose(n,6)*choose(12-n,6-d)
        if n==6:
            assert a==b
        if n>6:
            assert 1-a+b<=F(13*d,12)
assert F(7,12)*F(12,13)==1-F(6,13)
s=F(94,100)
assert s*F(124,1000)<F(1167,10000)<s*(F(1247,10000)-F(5,100000))
score=s*F(3,8)*(F(85,100)*F(999,1000)**11*F(59,100)-F(15,10**6)-F(5,24)*((1+F(61,100)**2)/2+F(5,10000)))-F(24,100000)
assert score>F(12,100)
print("13 charges x 4096 masks; score lower",score)
