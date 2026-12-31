from fractions import Fraction as F
from math import comb
t=F(2,5)
p=(1+t)/2
q=1-p
z=t/p**2
zp=(1-t)/(2*p**3)
J=4/(1-t*t)
for w,terms in [(p**4,[(4,1,1),(0,-1,3),(-2,1,2)]),(4*q*p**3,[(2,0,1),(-1,0,2)]),(4*q*q*p*p,[(1,0,1),(-1,0,1)])]:
    d=sum(m for b,c,m in terms)
    assert sum(m*b for b,c,m in terms)==sum(m*c for b,c,m in terms)==0
    J+=w*sum(m*(b+2*c*z)**2/(1+b*z+c*z*z) for b,c,m in terms)/d*zp*zp
print('J_t',J,'risk constant lower',25/J)
assert 25/J>F('3.27')
from itertools import combinations,product
for m in (4,8):
    masks=list(combinations(range(m),m//2))
    assert sum(1 if ((0 in x)==(1 in x)) else -1 for x in masks)*(m-1)==-len(masks)
for D in range(5):
    groups={}
    for S in combinations(range(4),2):
        groups.setdefault(tuple(i for i in S if i<D),[]).append(set(S))
    for words in groups.values():
        d=len(words)
        B=[[z**(len(i^j)//2) for i in words] for j in words]
        if d==6:
            spec=[1+4*z+z*z]+[1-z*z]*3+[(1-z)**2]*2
        else:spec=[1+(d-1)*z]+[1-z]*(d-1)
        C=[[int(i==j) for i in range(d)] for j in range(d)]
        for k in range(1,d+1):
            C=[[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in C]
            assert sum(C[j][j] for j in range(d))==sum(y**k for y in spec)
print('block spectral moments and balanced signs passed')
