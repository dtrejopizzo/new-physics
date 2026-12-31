from fractions import Fraction as F
from math import comb,isqrt
tau=F(94000,99994)
def block(l):
    if not l:return 0
    a=sorted((k*(l+1-k) for k in range(1,l+1)),reverse=True)
    roots=[isqrt(x*10**16) for x in a]
    best=F(sum(a))
    for w in range(1,l+1):
        s=sum(roots[:w])
        if roots[w-1]*(w+1)<s:continue
        D=[F(r*(w+1),s) for r in roots[:w]]+[F(1)]*(l-w)
        assert min(D)>=1 and sum(D)==l+1
        best=min(best,sum(x/y for x,y in zip(a,D)))
    return 4*best
def bound(n):
    return sum((comb(n,k)-(comb(n,k-1) if k else 0))*block(n-2*k) for k in range(n//2+1))/2**n
B=[bound(i) for i in range(41)]
for n in range(1,len(B)):
    x=sum(comb(n,k)*tau**k*(1-tau)**(n-k)*B[k] for k in range(n+1))/n
    print(n,int(x*10**6)+1)
    if n<=20:
        assert x<F(1624,1000)
        assert (1-F(n,2000))*x+F(n,2000)*2*tau<F(1627232,10**6)
    if n==21:assert x>F(1627232,10**6)
assert B[1]==1 and B[2]==F(8,3)
from itertools import combinations
from collections import defaultdict
D=defaultdict(list)
for k in range(5):
    for r in combinations(range(4),k):
        D[k,sum(i//2 for i in r),sum(i%2 for i in r)].append(r)
assert [v for v in D.values() if len(v)>1]==[[(0,3),(1,2)]]
print('only collision',D[2,1,1])
g=F(835952,10**6)
q=g+F(11428,10**6)
lb=F(99,100)*g*g*(1/(q+F(300,99000))+F(299,300)/q)
print('rounded interacting lower',lb*10**6//1)
assert lb>F(1627232,10**6)
