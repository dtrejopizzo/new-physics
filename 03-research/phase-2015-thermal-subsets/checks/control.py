from fractions import Fraction as Q
from itertools import permutations,combinations
from math import prod
b=[Q(9,10),Q(4,5),Q(0),Q(1,3)]
count=0
for k in range(5):
    for order in permutations(range(4),k):
        f=[Q(0)]*4
        for j,i in enumerate(order):
            f[i]=prod(b[h]**2 for h in order[:j])
        for r in range(5):
            for S in combinations(range(4),r):
                gap=1-prod(b[i]**2 for i in S)-sum((1-b[i]**2)*f[i] for i in S)
                assert gap>=0
                if set(S)==set(order[:r]) and r<=k:
                    assert gap==0
                count+=1
assert 1-b[0]**2<(1-b[1]**2)*b[0]**4
assert Q(81,181)>Q(4,9)
print(count,'subset checks')
print('variance',1+1/b[0]**2,'minimum contrast squared',Q(81,181))
