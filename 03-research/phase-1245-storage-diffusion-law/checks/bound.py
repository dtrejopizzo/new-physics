from fractions import Fraction as F
N=100000
p=F(4,5)
a=F(2,10**13)
s2=N*(N+1)*(2*N+1)//6
tails=sum(((N+i)*(N-i+1)//2)**2 for i in range(1,N+1))
J=p*N-a*p*p*s2+a*a*p**3*tails
x=F(314159,100000*1392)
r=x*x-x**4/12
bound=r+(1-r/2)/(1+J)
print('Lower risk in trillionths',int(bound*10**12))
assert bound>F(176,10**7)
from math import factorial
def atan(x,n):
    return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
assert 16*atan(F(1,5),12)-4*atan(F(1,239),13)>F(314159,100000)
# Prefix centered Gram for uniform subsets. Integer frequencies.
from itertools import combinations
from math import comb
for n in range(2,9):
    for j in range(n+1):
        rows=[[n*sum(i<t for i in subset)-t*j for t in range(n+1)] for subset in combinations(range(n),j)]
        for t in range(n+1):
            for u in range(t,n+1):
                assert (n-1)*sum(row[t]*row[u] for row in rows)==comb(n,j)*j*(n-j)*t*(n-u)
print('Conditional prefix Gram through eight survivors OK')
