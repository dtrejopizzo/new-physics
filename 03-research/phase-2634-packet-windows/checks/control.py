from fractions import Fraction as F
from math import factorial,comb
# finite matrix test of the two boundary contractions with nonempty sea
R=range(8)
def add(A,B,s=1):return [[x+s*y for x,y in zip(a,b)] for a,b in zip(A,B)]
def mul(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def tr(A):return sum(A[i][i] for i in R)
def ann(i):
    return [[int(j==k+(1<<i) and not(k>>i&1))*(-1)**bin(k% (1<<i)).count('1') for j in R] for k in R]
a=[ann(i) for i in range(3)]
b=[list(zip(*m)) for m in a]
f=[F(1,5),F(2,7),F(1,2)]
mass=[F(1)]*8
for x in R:
    for i in range(3):mass[x]*=f[i] if x>>i&1 else 1-f[i]
def E(X):return sum(mass[i]*X[i][i] for i in R)
count=0
for x in R:
    for y in R:
        if bin(x^y).count('1')%2:continue
        X=[[int(i==x and j==y) for j in R] for i in R]
        for i in range(3):
            for j in range(3):
                Y=add(mul(a[i],X),mul(X,a[i]),-1)
                Z=add(mul(b[j],Y),mul(Y,b[j]))
                assert E(mul(mul(a[i],X),b[j]))==(i==j)*(1-f[i])*E(X)+(1-f[i])*(1-f[j])*E(Z)
                count+=1
print('CAR matrix identities',count)
for n in (8,16,32):
    N=2**(32*n)
    h=F(1,2**(4*n))
    assert N*h**4>=n**4
    assert sum(comb(n,j) for j in range(n+1))==2**n
    print('degree and mesh denominator',n,h.denominator)
