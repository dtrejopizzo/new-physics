from fractions import Fraction as F
from math import comb
# Uniform auxiliary stamp error in [-1,1] bin units
def moment(i):
    return F(i%2==0,i+1)
P=[[F(1)]]
for m in range(1,9):
    p=[F(0)]*m+[F(1)]
    for i in range(m):
        for j,a in enumerate(P[i]):
            p[j]-=comb(m,i)*moment(m-i)*a
    P.append(p)
    assert all(sum(p[i]*comb(i,j)*moment(i-j) for i in range(j,m+1))==(j==m) for j in range(m+1))
    n=m+1
    from math import prod
    gap=prod(F(4*(j-i)-3,2) for i in range(n) for j in range(i+1,n))
    det=gap/F(2**n)
    assert det>0
    print('degree',m,'determinant lower',det,'statistical power',F(2,2*m+4))
