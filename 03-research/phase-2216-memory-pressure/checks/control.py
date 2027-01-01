from fractions import Fraction as F
from itertools import product
from collections import Counter
q=F(99,100)
b=(1-q)/3
lo,hi=4*b,4*q
assert lo==F(1,75) and hi==F(99,25)
print('cut factors',lo,hi)
# Integer likelihoods given a zero string of observed differences.
# All other outcomes reduce by an invertible per-site translation.
for n in range(1,8):
    marg={s:Counter() for s in product((0,1),repeat=n)}
    for x in product(range(4),repeat=n):
        weight=297**sum(u==v for u,v in zip(x,x[1:]))
        for s,c in marg.items():
            c[tuple(a for a,t in zip(x,s) if t)]+=weight
    best=[F(0)]*(n+1)
    for s,c in marg.items():
        assert sum(c.values())==4*300**(n-1)
        best[sum(s)]=max(best[sum(s)],F(max(c.values()),sum(c.values())))
    assert best==[1]+[q**(k-1)/4 for k in range(1,n+1)]
    print('length',n,'all subset maxima verified',len(marg))
# Rotation of the zero-difference maximally entangled vector.
p=q*F(99,100)+b*F(1,100)
assert p>F(98,100)
assert (q-b)**4*F(99,10000)>0
single=F(19,20)*p**131/4
for m in range(1,100001):
    if 1-(1-single)**m>F(1,20)+F(11,5000000000):break
assert m<100000
print('rotated worst link success',p)
print('one-pair trigger lower ppm',int(single*10**6))
print('pairs crossing size',m,'trigger lower ppm',int((1-(1-single)**m)*10**6))
print('independent vs linked success for 66 labels, ratio floor',int((4*q)**65))
