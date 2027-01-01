from fractions import Fraction as F
from itertools import product
for a,b,r in product(range(1,6),range(1,6),range(1,21)):
    ratio=F(r,10)
    det=a*a*b*b-(a*b*ratio)**2
    assert det==a*a*b*b*(1-ratio**2)
    assert (det>0)==(r<10) and (det<0)==(r>10)
print("point determinants",500)
count=0
for path in product(range(3),repeat=9):
    if sum(path)<12:
        continue
    s=0
    for v in path:
        s+=v
        if s>=3:
            break
    assert 3<=s<=4 and sum(path)-s>=8
    count+=1
print("activity paths",count)
