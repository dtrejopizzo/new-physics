from itertools import combinations, permutations, product
from fractions import Fraction as F
def sign(word):
    return (-1)**sum(x>y for x,y in combinations(word,2))
pairs=list(combinations(range(4),2))
def comp(ab):
    return tuple(i for i in range(4) if i not in ab)
for perm in permutations(range(4)):
    for ab in pairs:
        cd=comp(ab)
        assert sign(tuple(perm[k] for k in ab+cd))==sign(perm)*sign(ab+cd)
# Restrict the signed complement to 02,03,12,13.
basis=list(product((0,1),(2,3)))
def J(i):
    a=basis[i]
    return basis.index(comp(a)),sign(a+comp(a))
for i in range(4):
    k,s=J(i)
    assert J(k)==(i,s)
    for bit in (1,2):
        j=i^bit
        h,t=J(j)
        assert h==k^bit and s==-t
        # Y has imaginary coefficient +i on 0 and -i on 1.
        assert -t*(1 if not i&bit else -1)==-s*(1 if not k&bit else -1)
for i in range(101):
    p=F(i,100)
    assert 16*p*(1-p)<=16*(F(2,9)+(p-F(1,3))/3)
assert 3*F(1,4)*16*F(2,9)==F(8,3)
print('144 complement signs, 8 spin flips, 101 tangent bounds OK')
