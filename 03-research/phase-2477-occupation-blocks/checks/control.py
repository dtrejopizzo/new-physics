from fractions import Fraction as F
for m in range(2,501):
    k=1
    total=0
    while k<=m:
        d=min(k,m-k+1)
        n=m-k+1
        l=d*n-d*(d+1)//2
        if n>=2:
            assert 4*l>=d*n and l<=d*m
        total+=l
        k*=2
    assert total==m*(m-1)//2
for a in range(1,101):
    w=F(a,100)
    t=w**4
    assert t/w<=w*w and t*t/w<=w and t/(w*w)<=w
print('499 partitions and 100 allocation scales passed')
