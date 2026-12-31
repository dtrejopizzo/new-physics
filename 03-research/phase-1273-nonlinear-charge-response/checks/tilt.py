from fractions import Fraction as F
from itertools import product
def moment(n):
    if n<0 or n%2:
        return 0
    return 1 if n==0 else (n-1)*moment(n-2)
count=0
for i,j in product(range(21),repeat=2):
    assert (i*j*moment(i+j-2)-(i+j)*moment(i+j)+moment(i+j+2)
            ==i*j*moment(i+j-2)+moment(i+j))
    count+=1
for weights in product(range(1,5),repeat=4):
    p=[F(x,sum(weights)) for x in weights]
    mean=sum(i*x for i,x in enumerate(p))
    g=[sum(p[i]*(i-mean) for i in range(j,4)) for j in range(1,4)]
    assert min(g)>0
    for h in ([0,1,2,3],[1,-1,4,0],[1,1,1,1]):
        assert sum(p[i]*(i-mean)*h[i] for i in range(4))==sum(g[i]*(h[i+1]-h[i]) for i in range(3))
        count+=1
print(count,"Gaussian polynomial and posterior summation identities")
