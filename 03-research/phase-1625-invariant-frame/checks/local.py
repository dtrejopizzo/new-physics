from fractions import Fraction as F
from itertools import combinations,product
n=100000
def quartets(b):
    return sum((j-j%2)*(j-j%2-2)*(1+(j<b)) for j in range(1,b+1))//8
for b in range(4,26):
    assert quartets(b)==sum(i+l==j+k for i,j,k,l in combinations(range(b),4))
# Single-slot conditional covariance: the passive symmetrization map.
assert (F(3,4)+F(1,2))/2==F(5,8)
assert (F(3,4)*F(5,8))**2*32/9==F(25,32)
# Real quadratures as pairs of Gaussian integers. Check the joint
# quartic score on the three diagonal entries and six real/imaginary tests.
def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
grid=list(product(range(2),[(1,0),(0,1),(-1,0),(0,-1)]))
G=[[0]*9 for _ in range(9)]
for (i,a),(j,b),(k,c),(l,d) in product(grid,repeat=4):
    x=mul(a,d)
    y=mul(b,c)
    re,im=mul((x[0],-x[1]),y)
    p,q=i+l,j+k
    val=[0]*9
    if p==q:
        val[p]=re
    else:
        u={(0,1):3,(0,2):5,(1,2):7}[min(p,q),max(p,q)]
        val[u],val[u+1]=re,im*(1 if p<q else -1)
    for r in range(9):
        for s in range(9):
            G[r][s]+=val[r]*val[s]
# unnormalized mixed index 1 has coefficient 1/sqrt(2)
norms=[1,4,1,4,4,2,2,4,4]
assert all(F(G[i][j],8**4*64*norms[i])==F(i==j,2048) for i,j in product(range(9),repeat=2))
print("quartets",quartets(n),"frame diagonals", [G[i][i] for i in range(9)])
eps=F(1,10**13)
assert 4*n*(F(2,512)**8+F(1,2**256))<eps
for t in (F(8,100),F(11,100)):
    base=quartets(n)*t**8/2048
    lower=base/(1+32*eps/t**8)*(1-F(1,n))
    upper=base*(F(25,32)+16*eps/t**8)/(1-F(1,n))
    print(t,"joint lower floor",int(lower),"passive upper ceil",int(upper)+1,"ratio floor per mille",int(1000*lower/upper))
