from fractions import Fraction as F
from itertools import product
for d,k in [(4,1),(9,1),(9,3),(16,12)]:
    m=d-k
    def prob(n,j):
        p=F(1)
        for i,a in enumerate(n):
            g=F(i+1,2*m+2)+F(i==j,4)
            p*=g if a else 1-g
        return p
    total=loss=moment=F(0)
    for n in product(range(2),repeat=m):
        w=sum(prob(n,j) for j in range(m))/d
        ratio=k*prob(n,-1)/(d*w)
        total+=w
        moment+=w*ratio
        if ratio**2>F(k,d):
            loss+=w
    assert total==F(m,d) and moment==F(k,d) and loss**2<=F(k,d)
    print(d,k,2**m,total,moment,loss)
