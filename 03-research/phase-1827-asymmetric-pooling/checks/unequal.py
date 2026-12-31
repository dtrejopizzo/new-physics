from fractions import Fraction as F
from functools import lru_cache
alpha=F(43,25)
D,V,C=F(68,25),F(113,75),F(2,5)
det=D*V-C*C
@lru_cache(None)
def solve(x,y,odd):
    diag=[1,1,1,F(1,4),F(1,4),1,F(1,4),F(1,4),F(1,16)]
    n=5 if odd else 9
    A=[[F(diag[i]*(i==j)) for j in range(n)]+[F(i==0)] for i in range(n)]
    for k,q in enumerate([x,y]):
        l,z,c=([F(0)]*9 for _ in range(3))
        l[1+k],l[5],l[7-k]=-1,-1,1
        z[8],z[6+k],z[3+k]=F(1,2),-F(1,2),-F(1,2)
        c[4-k],c[0],c[2-k]=1,-1,-1
        for i in range(n):
            for j in range(n):
                A[i][j]+=q/(2*(1-q))*((V*l[i]*l[j]+D*z[i]*z[j]-C*(l[i]*z[j]+l[j]*z[i]))/det+c[i]*c[j]/alpha)
    d=F(1)
    for i in range(n):
        assert A[i][i]>0
        d*=A[i][i]
        A[i]=[v/A[i][i] for v in A[i]]
        for j in range(n):
            if i!=j:A[j]=[v-A[j][i]*u for v,u in zip(A[j],A[i])]
    return d,A[0][-1]
def gap(x,y):
    return F(5,18)*(4-x-y)-sum(solve(x,y,i)[1] for i in [0,1])/2
from math import comb
def poly(x,y):
    return gap(x,y)*solve(x,y,0)[0]*solve(x,y,1)[0]*((1-x)*(1-y))**6
def inverse(n):
    A=[[F(comb(n,j)*i**j*(n+1-i)**(n-j),(n+1)**n) for j in range(n+1)]
       +[F(i==j) for j in range(n+1)] for i in range(n+1)]
    for i in range(n+1):
        A[i]=[u/A[i][i] for u in A[i]]
        for j in range(n+1):
            if i!=j:A[j]=[u-A[j][i]*v for u,v in zip(A[j],A[i])]
    return [r[n+1:] for r in A]
def mul(A,B):
    return [[sum(u*v for u,v in zip(row,col)) for col in zip(*B)] for row in A]
def cut(row,t):
    a,b=[],[]
    while row:
        a.append(row[0]);b.append(row[-1])
        row=[(1-t)*u+t*v for u,v in zip(row,row[1:])]
    return a,b[::-1]
def split(M,t):
    a,b=zip(*(cut(row,t) for row in M))
    return list(zip(*a)),list(zip(*b))
def check(M,d=6):
    if min(map(min,M))>=0:return 1
    if not d:return 0
    v=[check(b,d-1) for a in split(M,F(1,2)) for b in split(a,F(1,2))]
    return sum(v) if all(v) else 0
A=inverse(7)
M=mul(mul(A,[[poly(F(i,8),F(j,8)) for j in range(8)] for i in range(8)]),list(zip(*A)))
def square(lo,hi):
    def axis(B):
        return split(list(zip(*split(B,hi)[0])),lo/hi)[1]
    return axis(axis(M))
def interval(M,a,b):
    return split(list(zip(*split(M,b)[0])),a/b)[1]
def basis(t):
    return [F(comb(7,j))*t**j*(1-t)**(7-j) for j in range(8)]
for x,y in [(F(4,5),F(2,5)),(F(99,100),F(3,10)),(F(2,3),F(2,3))]:
    assert mul(mul([basis(x)],M),[[v] for v in basis(y)])[0][0]==poly(x,y)
    assert gap(x,y)==gap(y,x)
for a,b in [(F(0),F(47,50)),(F(1,2),F(1))]:
    count=check(square(a,b))
    assert count
    print("nonnegative square",a,b,"leaves",count)
neg=interval(interval(M,F(98,100),F(99,100)),F(1,4),F(7,20))
assert max(map(max,neg))<0
print("strict negative gap box [0.98,0.99] x [0.25,0.35]")
def previous(x,y):
    r,s=1/x-1,1/y-1
    L=1/(5+F(86,25)*r)+1/(5+F(86,25)*s)+1/(25+F(142,5)*(r+s)+4*F(71,25)**2*r*s)
    return 1/(1+L)
x,y=F(4,5),F(2,5)
assert previous(x,y)>F(7,9)
J=F(5,7)*(F(7,9)-gap(x,y))
assert J<F(49,90)
print("seven-copy normalized upper",J)
assert gap(F(19,20),F(2,5))<0
print("failure of extension through 19/20 checked")
# Restriction endpoints must be evaluations in the original coordinates.
for i,x in enumerate([F(98,100),F(99,100)]):
    for j,y in enumerate([F(1,4),F(7,20)]):
        assert neg[7*j][7*i]==poly(x,y)
# At equal eigenvalues the two-index solve reduces to the folded normal equations.
def folded(q,odd):
    n=3 if odd else 6
    diag=[1,2,F(1,2),1,F(1,2),F(1,16)]
    l,z,c=[0,-1,0,-1,1,0],[0,0,-1,0,-1,1],[-1,-1,1,0,0,0]
    a=[[F(diag[i]*(i==j))+q/(1-q)*((V*l[i]*l[j]+D*z[i]*z[j]/4-C*(l[i]*z[j]+l[j]*z[i])/2)/det+c[i]*c[j]/alpha)
        for j in range(n)]+[F(i==0)] for i in range(n)]
    for i in range(n):
        a[i]=[v/a[i][i] for v in a[i]]
        for j in range(n):
            if i!=j:a[j]=[v-a[j][i]*u for v,u in zip(a[j],a[i])]
    return a[0][-1]
for i in range(8):
    for odd in (0,1):
        q=F(i,8)
        assert folded(q,odd)==solve(q,q,odd)[1]
print("four rectangle corners and sixteen balanced controls OK")
