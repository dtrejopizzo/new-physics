from fractions import Fraction as F
from itertools import combinations, product
pairs=list(combinations(range(4),2))
def m(pair):
    i=pairs.index(pair)
    return min(i,5-i)
for t,b in [(F(1,10),F(8,10)),(F(8,10),F(1,10))]:
 for eta in (F(9,10),F(1)):
    for w in pairs:
        mean=0
        for h,j,y in product(range(3),pairs,pairs):
            prob=F(1+(m(j)==h),24)
            for i in range(4):
                p=eta*(t*(i in j)+b*(i in w))
                prob*=p if i in y else 1-p
            mean+=prob*(1 if m(y)==h else F(-1,2))
        assert mean==eta**2*t**2/4
    print(t,eta,mean,'six baths')
a=2*1300*F(1271,20000)**2/F(9,4)
s=u=F(1)
for i in range(1,13):
    u*=a/i
    s+=u
assert s>100
print('exponent',a,'exp lower floor',int(s))
