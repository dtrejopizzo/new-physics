from fractions import Fraction as F
from itertools import product
def blocks(w,mu):
    out=[]
    for i,x in enumerate(w):
        if not out or sum(w[k] for k in out[-1])+x>mu:
            out.append([])
        out[-1].append(i)
    return out
count=0
for w in product((0,1,2,6),repeat=5):
    mu=4
    parts=blocks(w,mu)
    assert len(parts)<=1+4*F(sum(w),mu)
    for cut in range(6):
        # Rank-one kernel with coefficients sqrt(w_i).
        cost=0
        for part in parts:
            a=sum(w[i] for i in part if i<cut)
            b=sum(w[i] for i in part)
            if b:
                cost+=a-F(a*a,b)
        assert cost<=mu
        count+=1
for vals in ((8,8,2,1),(64,16,4,1)):
    for j in vals:
        for v in (F(1,3),F(1,2),F(2,3)):
            mask=[x>=v*j/(1-v) for x in vals]
            assert mask==sorted(mask,reverse=True)
            assert mask==[v<=F(x,x+j) for x in vals]
print(count,"weighted prefix tests and 24 threshold masks passed")
