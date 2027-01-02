from fractions import Fraction as F
for m in range(2,80):
    g=list(range(1,m+1))
    edges=[(i,j) for i in range(m) for j in range(i)]
    assert all(sum(i in e for e in edges)==m-1 for i in range(m))
    assert all(g[i]*g[j]-g[j]*g[i]==0 for i,j in edges)
for i in range(1,200):
    s=F(i,400)
    assert (2*s+2>=4*s+F(7,4))==(i<=50)
    w=2*s
    assert w**7<=w and w**5<=w*w
print('78 exterior grids and 199 exponent checks passed')
