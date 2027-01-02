from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
for b in range(1,7):
    peak=[]
    for k in range(1,b+1):
        pre=Counter()
        for t in product((0,4,5,6,7,8),repeat=b):
            if sum(x>=6 for x in t)!=1 or sum(x>=4 for x in t)>k: continue
            pre[tuple(x-2 if x>=6 else x for x in t)]+=1
        assert max(pre.values())==k
        peak.append(k)
        for p,q in [(F(1,8),F(1,3)),(F(1,50),F(1,10))]:
            cost=0
            for t in product(range(3),repeat=b):
                if t.count(2)>=2 or (t.count(2)==1 and t.count(1)>=k):
                    cost+=p**t.count(2)*(q-p)**t.count(1)*(1-q)**t.count(0)
            tail=sum(comb(b-1,j)*q**j*(1-q)**(b-1-j) for j in range(k,b))
            assert cost<=comb(b,2)*p*p+b*p*tail
            assert tail<=comb(b-1,k)*q**k
    print("bundles",b,"max preimages",peak)
