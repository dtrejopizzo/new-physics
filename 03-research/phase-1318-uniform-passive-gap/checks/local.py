from itertools import combinations, permutations
from math import comb
def det(a):
    if not a:
        return 1
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in a[1:]]) for j,x in enumerate(a[0]))
for L in (3,4,5):
    n=2*L
    X=[[((i+j+1)**2+i*j*5)%17-8 for j in range(n)] for i in range(n)]
    def residual(t,i,l,j,k):
        def minor(s,U):
            return det([[int(a==b)+t*X[a][b] for b in (k,s)+U] for a in (j,s)+U])
        return sum(minor(i,U)-minor(l,U) for U in combinations(sorted(set(range(n))-{i,l,j,k}),L-2))
    for i,l,j,k in permutations(range(4)):
        q=X[j][k]*(X[i][i]-X[l][l])-X[j][i]*X[i][k]+X[j][l]*X[l][k]
        # omit degree 4 by Richardson cancellation, degree at most five
        f=lambda t:residual(t,i,l,j,k)
        assert 16*(f(1)+f(-1))-f(2)-f(-2)==24*comb(n-4,L-2)*q
    print('L',L,'quadratic minor identity: 24 ordered cases')
