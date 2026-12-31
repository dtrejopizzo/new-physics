"""Exact principal minors over Gaussian rationals, including singular blanks."""
from fractions import Fraction as F
from itertools import combinations, permutations
def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def det(A,S):
    z=w=0
    for p in permutations(S):
        a=(-1)**sum(i>j for i,j in combinations(p,2)),0
        for i,j in zip(S,p):a=mul(a,A[i][j])
        z+=a[0]
        w+=a[1]
    assert not w and z>=0
    return z
def gram(cols,n):
    def entry(i,j):
        terms=[mul(c[i],(c[j][0],-c[j][1])) for c in cols]
        return tuple(map(sum,zip(*terms)))
    return [[entry(i,j) for j in range(n)] for i in range(n)]
h=F(1,2)
for extra in (0,1,2):
    n=4+extra
    cols=[[(h,0),(0,h),(-h,0),(0,-h)]+[(0,0)]*extra]
    if extra==2:cols.append([(0,0)]*4+[(1,0),(0,0)])
    P=gram(cols,n)
    # Rotate first row into an unused port by a rational orthogonal split.
    def split(c):
        if not extra:return c
        d=c.copy()
        for i,t in [(0,F(3,5)),(-1,F(4,5))]:d[i]=tuple(t*x for x in c[0])
        return d
    cols=list(map(split,cols))
    P=gram(cols,n)
    endpoints=[gram(cols+[split([(h,0),(0,s*h),(h,0),(0,s*h)]+[(0,0)]*extra)],n) for s in (1,-1)]
    for q in (F(1,100),F(1,3),F(4,5)):
        total=[0,0]
        tv=fi=0
        for m in range(len(cols)+2):
            for S in combinations(range(n),m):
                a,b=[q**m*(1-q)**(len(cols)+1-m)*det(A,S) for A in endpoints]
                total[0]+=a
                total[1]+=b
                tv+=abs(a-b)/2
                if a+b:fi+=(a-b)**2/(2*(a+b))
        assert total==[1,1] and fi<=tv and tv**2<=4*q**3*(1+q)
        assert fi==q*q/2
        print(n,q,tv,fi)
