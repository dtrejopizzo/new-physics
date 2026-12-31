from fractions import Fraction as Q
from functools import lru_cache

cases=0
for n in range(2,7):
    N=2**n
    # Two labels per input, each label has two possible inputs.
    def weights(x):
        a=Q(1+x%3,4)
        return {x:a,(x+1)%N:1-a}
    @lru_cache(None)
    def tv(x,y):
        A,B=weights(x),weights(y)
        return sum(abs(A.get(z,0)-B.get(z,0)) for z in set(A)|set(B))/2
    def prob(x,p):
        k=bin(x).count("1")
        return p**k*(1-p)**(n-k)
    for x in range(N):
        assert sum(x in weights(y) for y in range(N))==2
        assert sum((-1)**bin(x&y).count("1") for y in range(N))==N*(x==0)
    p,q=Q(1,8),Q(1,3)
    P=[prob(x,p) for x in range(N)]
    U=[prob(x,q) for x in range(N)]
    distance=Q(0)
    for u in range(N):
        for v in range(N):
            x=u
            length=Q(0)
            for i in range(n):
                y=(x&~(1<<i))|(v&(1<<i))
                length+=tv(x,y)
                x=y
            assert x==v and tv(u,v)<=length
            distance+=U[u]*P[v]*tv(u,v)
            cases+=1
    assert distance>=1-sum(sorted(U,reverse=True)[:2])
    for i in range(n):
        tilt=Q(0)
        for x in range(N):
            likelihood=Q(1)
            for j in range(i+1,n):
                likelihood*=q/p if x&(1<<j) else (1-q)/(1-p)
            tilt+=P[x]*likelihood
        assert tilt==1
print(cases,"overlapping-filter paths, 20 suffix laws and 124 Walsh checks passed")
