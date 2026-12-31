from fractions import Fraction as F
for M in (8,27,64,125):
    r=next(i for i in range(M+1) if i**3==M)
    a=[F(1,2**(M+j)) for j in range(1,M+1)]
    for count in (r,M):
        c=[F(1) if i<count else F(1,M) for i in range(M)]
        assert sum(x*y*y for x,y in zip(a,c))<=2*a[0]
        shift=a[-1]/4
        assert sum((x*y)**2/(x-shift) for x,y in zip(a,c))<4*a[0]-shift
        if count==r:
            assert sum(c)**2/M<=(r+1)**2*F(1,M)
        else:
            assert sum(c)**2/M==M
print("8 shifted Schur and relative-budget cases passed")
