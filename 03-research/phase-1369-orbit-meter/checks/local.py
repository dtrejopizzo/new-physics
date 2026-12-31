from fractions import Fraction as F
from math import comb
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def sub(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def bracket(a,b):
    return sub(mul(a,b),mul(b,a))
def mean(a):
    return sum(F(3-i,6)*a[i][i] for i in range(3))
def link(i):
    k=[[0]*3 for _ in range(3)]
    k[i][i+1],k[i+1][i]=1,-1
    p=[[F(int(i<=j<=i+1 and i<=l<=i+1),2) for j in range(3)] for l in range(3)]
    assert mul(p,p)==p
    return k,p
x,a=link(0)
y,b=link(1)
assert mean(bracket(x,y))==0 and bracket(x,y)[0][2]==1
jac=[[-mean(bracket(k,p)) for k in [x,y]] for p in [a,b]]
assert jac==[[F(-1,6),0],[0,F(-1,6)]]
print('raw orbit determinant',jac[0][0]*jac[1][1])
for n in range(1,33):
    for d in (2,3,5):
        p=F(1,d)
        m4=sum(comb(n,j)*p**j*(1-p)**(n-j)*(F(j,n)-p)**4 for j in range(n+1))
        assert n*n*m4<=4
print('binomial fourth moment checks',32*3)
