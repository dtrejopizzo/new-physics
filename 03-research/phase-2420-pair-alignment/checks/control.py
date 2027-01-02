from itertools import combinations,product
from fractions import Fraction as F
for m in range(2,8):
    p=m//2
    q=m-p
    edges=list(combinations(range(m),2))
    L=len(edges)
    gram=[[0]*L for _ in edges]
    total=n=0
    for A in combinations(range(m),p):
        for e in product((-1,1),repeat=m):
            v=[e[i]*e[j]*((i in A)-(j in A)) for i,j in edges]
            for i,x in enumerate(v):
                for j,y in enumerate(v):
                    gram[i][j]+=x*y
            total+=(sum((i+1)*x for i,x in enumerate(v))**2+sum((L-i)*x for i,x in enumerate(v))**2)**2
            n+=1
    assert all(L*gram[i][j]==n*p*q*(i==j) for i in range(L) for j in range(L))
    assert F(total,n)<=9*(2*sum(i*i for i in range(1,L+1)))**2
    print(m,L,n,"passed")
