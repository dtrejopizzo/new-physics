from fractions import Fraction as F
from itertools import product
count=0
for length in range(1,9):
    for seq in product((0,1),repeat=length):
        c=cost=F(0)
        h=F(3,5)
        for j in reversed(range(length)):
            if seq[j]:
                cost+=(1-h*h)*c*c
                c*=h
            else:
                cost+=(j+1)**2
                c+=(-1)**j*(j+1)
        u=[i for i in range(length) if not seq[i]]
        a=lambda i:(-1)**i*(i+1)
        direct=1-2*sum(a(i)*h**sum(seq[:i]) for i in u)
        direct+=sum(a(i)**2 for i in u)
        direct+=sum(a(i)*a(j)*h**sum(seq[min(i,j):max(i,j)]) for i in u for j in u)
        assert direct==cost+(1-c)**2
        count+=1
print(count,'formal one-site covariance identities')
