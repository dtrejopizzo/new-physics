from fractions import Fraction as F
from math import comb
assert 64**5>3**5*2**22 and 3**75<2**119
assert F(134,45)*F(25,23)==F(670,207)>F(323,100)
count=0
for n in range(1,11):
    l=(n+2)//3
    rank=1+sum(comb(n,k) for k in range(l+1))
    assert rank**3*4**n<=27*27**n
    for p in [F(1,5),F(1,4096)]:
        succ=fail=tail=F(0)
        for x in range(2**n):
            k=bin(x).count('1')
            prob=p**k*(1-p)**(n-k)
            if k>=l: tail+=prob
            for i in range(n):
                y=x^(1<<i)
                ky=bin(y).count('1')
                cost=prob/4**(i+1)
                if k>l and ky<=l: succ+=cost
                if ky>l: fail+=cost
                count+=1
        assert succ<=tail and fail<=tail
        if p==F(1,4096): assert tail<=F(1,8**n)
print(count,'weighted flips, 10 flag bounds and exact exponent comparisons passed')
