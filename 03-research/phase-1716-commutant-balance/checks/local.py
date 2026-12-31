from fractions import Fraction as F
from itertools import combinations
for n in range(2,11,2):
    k=n//2
    masks=[sum(1<<i for i in a) for a in combinations(range(n),k)]
    m=len(masks)
    assert len(set(masks))==m
    # [X_mask,sum Y] in binary Pauli notation has labels (mask xor bit,bit)
    words=[(s^(1<<i),1<<i) for s in masks for i in range(n) if s&(1<<i)]
    assert len(set(words))==m*k
    for h in range(11):
        e=F(h,10)
        a,b=(1+e)/(2*m),(1-e)/(2*m)
        deficit=m*(a-b)**2/(a+b)*k
        assert deficit==e*e*k
        assert deficit/m==m*k*(a-b)**2
    print(n,m,k)
for i in range(41):
    a=F(i,40)
    b=1-a
    # pure two-qubit Schmidt state, tangent swaps the first qubit
    accessible=4*(a-b)**2
    complementary=16*a*b
    assert accessible+complementary==4
print('41 Schmidt balances OK')
