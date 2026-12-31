from fractions import Fraction as Q
from itertools import combinations
# M=k^2, q=1/2. Coordinates in orthogonal output basis with w only
# scaled to squared length 1/2.
for k in (1,2,3,4):
    m=k*k
    n=4+2*m
    weight=[1,1,1,Q(1,2)]+[1]*(2*m)
    d=[0,0,0,1]+[Q(1,2*k)]*(2*m)
    cols=[[int(i==j) for i in range(n)] for j in range(3)]
    cols += [[int(i==4+2*j)-int(i==5+2*j) for i in range(n)] for j in range(m)]
    # Tail input columns represent sqrt(2) times a normalized tail.
    gram=[[0]*len(cols) for _ in cols]
    for a,b in combinations(range(n),2):
        v=[x[a]*d[b]-x[b]*d[a] for x in cols]
        if a<4<=b:
            j,s=divmod(b-4,2)
            for l,x in enumerate(v):
                assert x==(Q(int(l==a),2*k) if a<3 else (2*s-1)*int(l==3+j))
        for i,x in enumerate(v):
            if x:
                for j,y in enumerate(v):
                    gram[i][j]+=weight[a]*weight[b]*x*y
    assert all(x==int(i==j)*(1+(i>=3)) for i,row in enumerate(gram) for j,x in enumerate(row))
    print(m,'tails: signed single-click maps and full two-electron Gram passed')
