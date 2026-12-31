from itertools import combinations
from fractions import Fraction as F
from math import prod
def match(s):
    if not s:
        yield ()
    else:
        for j in s[1:]:
            for rest in match(tuple(i for i in s[1:] if i!=j)):
                yield ((s[0],j),)+rest
M=list(match(tuple(range(6))))
assert len(M)==15
for m in M:
    assert sum(set(m)<=set(t) for t in M)==1
C=list(combinations(range(6),3))
def det(B):
    (a,b,c),(d,e,f),(g,h,i)=B
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def test(U):
    norms=[sum(x*x for x in a) for a in U]
    assert all(norms) and all(sum(x*y for x,y in zip(U[i],U[j]))==0 for i,j in combinations(range(6),2))
    def sq(Y,A):
        return det([[U[i][j] for j in A] for i in Y])**2
    return sum(F(sum(sq(Y,A)*sq(Y,tuple(j for j in range(6) if j not in A)) for A in C),prod(norms[i] for i in Y)**2) for Y in C)/10
V=[[0 if i==j else 1 if i*j==0 or (i-j)%5 in (1,4) else -1 for j in range(6)] for i in range(6)]
assert test(V)==F(416,3125)>F(1,10)
print('15 matchings; unique edge partition for three doubled distinct phases')
print('conference mixer local Fisher fraction',test(V))
