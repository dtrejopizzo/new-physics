from fractions import Fraction as F
from itertools import product
def mat(f): return [[F(f(i,j)) for j in range(4)] for i in range(4)]
def tr(a): return mat(lambda i,j:a[j][i])
def mul(a,b): return mat(lambda i,j:sum(a[i][k]*b[k][j] for k in range(4)))
def lin(*pairs): return mat(lambda i,j:sum(c*a[i][j] for c,a in pairs))
def sq(a): return mul(tr(a),a)
I=mat(lambda i,j:i==j)
A=mat(lambda i,j:int(j&1 and i==j-1))
B=mat(lambda i,j:(1-2*(j&1))*int(j>=2 and i==j-2))
for k in range(21):
    z=F(k,10)
    r,s=(1-z*z)/(1+z*z),2*z/(1+z*z)
    H=tr(lin((r,A),(s,B)))
    P=mat(lambda i,j:i==j==0)
    Q=mat(lambda i,j:i==j==3)
    a,b=sq(mul(A,H)),sq(mul(H,A))
    assert a==lin((1,sq(H)),(-s*s,P))
    assert b==lin((1,sq(A)),(-s*s,Q))
    assert lin((1,I),(-1,sq(A)),(-1,sq(H)),(1,a),(1,b))==lin((1,I),(-s*s,P),(-s*s,Q))
n=0
for a,b,c,d in product(range(4),repeat=4):
    for x,y in product(map(F,['1/3','1','2','5/4']),repeat=2):
        p,t=x*y,x/y
        assert (a+b*x*x+c*y*y+d*p*p)/p==a/p+b*t+c/t+d*p
        assert (a/p+d*p)**2-4*a*d==(a/p-d*p)**2
        n+=1
print('21 CAR overlap tests and',n,'threshold identities OK')
