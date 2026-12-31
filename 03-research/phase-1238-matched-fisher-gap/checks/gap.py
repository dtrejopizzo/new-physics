from fractions import Fraction as F
from itertools import combinations
# Polynomial identity on a real basis of Hermitian zero-row-sum matrices.
# Integer real and imaginary parts represented separately.
edges=list(combinations(range(5),2))
def basis(i,j,imag):
    a=[[0]*5 for _ in range(5)]
    if imag:
        for u,v in [(i,j),(j,4),(4,i)]:
            a[u][v]=1
            a[v][u]=-1
    else:
        a[i][i]=a[j][j]=1
        a[i][j]=a[j][i]=-1
    return a
for im in [False,True]:
    B=[basis(i,j,im) for i,j in edges if not im or j<4]
    for x in B:
        for y in B:
            a=[[s+t for s,t in zip(u,v)] for u,v in zip(x,y)]
            n=sum(t*t for row in a for t in row)
            d=sum(a[i][i]**2 for i in range(5))
            t=sum(a[i][i] for i in range(5))
            val=sum((a[m][i]-a[m][j]-a[l][i]+a[l][j])**2
                    for i,j in edges for m,l in edges if len({i,j,m,l})==4)
            assert val==(12-2*im)*n-20*d+t*t
r=F(1,25)
err=F(4,5)*r*(1+r)
low=(F(1,5)-err-F(1,15))*F(5,2)
high=(F(1,5)+err-(1-r*r)/15)*F(5,2)
assert low>0 and 9*low>4*high
gap=2*r*r/32
delta=F(10,50**8)
assert 12*delta<F(2,10**6)**2 and 6*delta<F(2,10**6)**2
print('Frame identity by polarization. Squared diagonal interval',low,high)
print('Ideal gap',gap,'capture TV',delta,'gap after capture above',gap-F(4,10**6))
