from fractions import Fraction as Q
from itertools import product
n=0
for d in range(2,7):
    eta=Q(1,16)
    threshold=Q(1,4*d)
    for weights in product(range(4),repeat=d):
        ss=[eta*Q(w,max(1,sum(weights))) for w in weights]
        k=sum(s>threshold for s in ss)
        assert Q(k,d)<=Q(1,4)
        assert d*sum(s*s for s in ss if s<=threshold)<=eta/4
        assert eta*k/d<=eta/4
        n+=1
for d in (64,256,1024):
    ss=[Q(1,16)]+[Q(0)]*(d-1)
    assert sum(s>Q(1,4*d) for s in ss)==1
for x,y in product(range(32),repeat=2):
    assert -x*x+x*y<=Q(y*y,4)
print(n,'budget cases, 3 concentrated cases, 1024 absorption checks')
