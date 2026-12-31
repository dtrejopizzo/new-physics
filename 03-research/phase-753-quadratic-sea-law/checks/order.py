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
for extra in (0,1,2,3):
    n=4+extra
    cols=[[(h,0),(0,h),(-h,0),(0,-h)]+[(0,0)]*extra]
    if extra>=2:cols.extend([[(int(i==j),0) for i in range(n)] for j in range(4,n-1)])
    P=gram(cols,n)
    # Rotate first row into an unused port by a rational orthogonal split.
    def split(c):
        if not extra:return c
        d=c.copy()
        for i,t in [(0,F(3,5)),(-1,F(4,5))]:d[i]=tuple(t*x for x in c[0])
        if extra==3:
            for i,j in [(0,4),(1,4),(2,5),(0,2)]:
                x,y=d[i],d[j]
                d[i]=tuple((3*a+4*b)*F(1,5) for a,b in zip(x,y))
                d[j]=tuple((4*a-3*b)*F(1,5) for a,b in zip(x,y))
        return d
    cols=list(map(split,cols))
    P=gram(cols,n)
    endpoints=[gram(cols+[split([(h,0),(0,s*h),(h,0),(0,s*h)]+[(0,0)]*extra)],n) for s in (1,-1)]
    for q in (F(1,100),F(1,3),F(4,5)):
        total=[0,0]
        tv=fi=mass=rem=weighted=0
        for m in range(len(cols)+2):
            for S in combinations(range(n),m):
                a,b=[q**m*(1-q)**(len(cols)+1-m)*det(A,S) for A in endpoints]
                d=[F(P[i][i][0]) for i in S]
                assert all(d)
                B0=q**m*(1-q)**(len(cols)+1-m)*det(P,S)
                v=[split([(h,0),(0,h),(h,0),(0,h)]+[(0,0)]*extra)[i] for i in S]
                D=sum((x*x+y*y)/di for (x,y),di in zip(v,d))
                off=sum(mul(mul((v[i][0],-v[i][1]),P[r][s]),v[j])[0]/(d[i]*d[j])
                        for i,r in enumerate(S) for j,s in enumerate(S) if i!=j)
                M=B0*(1+D)
                T=B0*off
                R=a-M+T
                assert R>=0
                mass+=M
                rem+=R
                if M:weighted+=T*T/M
                total[0]+=a
                total[1]+=b
                tv+=abs(a-b)/2
                if a+b:fi+=(a-b)**2/(2*(a+b))
        assert total==[1,1] and fi<=tv and tv**2<=4*q**3*(1+q)
        if extra<3:assert fi==q*q/2
        else:assert weighted>0
        assert mass==1-q*q and rem<=(2-q)*q*q and weighted<=(1-q)*q*q
        print(n,q,rem,weighted,fi)
