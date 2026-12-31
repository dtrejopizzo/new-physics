from itertools import combinations,product
from fractions import Fraction as F
def pf(A,I):
    if not I:
        return 1
    return sum((-1)**(j+1)*A[I[0]][I[j]]*pf(A,I[1:j]+I[j+1:]) for j in range(1,len(I)))
for seed in range(1,6):
    A=[[F((j-i)*(i*j+seed),47) for j in range(10)] for i in range(10)]
    for s in (-1,1):
        d=1+s*A[0][1]
        B=[[A[i][j]+s*(A[0][j]*A[1][i]-A[0][i]*A[1][j])/d for j in range(10)] for i in range(10)]
        for k in range(0,9,2):
            for I in combinations(range(2,10),k):
                assert d*pf(B,I)==pf(A,I)+s*pf(A,(0,1)+I)
for n in range(2,11):
    for D in (n,2**(n-1)):
        assert 1-D+2**n*F(D-1,2**n)==0
print('1280 Pfaffian update cases; 18 noise crossing identities')
