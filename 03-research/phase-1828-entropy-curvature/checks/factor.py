"""Rational algebra controls for AG and AH. No sampled optimality claim."""
from fractions import Fraction as F

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def sub(x,y):
    return [a-b for a,b in zip(x,y)]

def test(points, reports, k):
    n=len(points)
    checks=0
    for b in reports:
        for i,x in enumerate(points):
            for j,y in enumerate(points):
                if i==j:
                    continue
                edge=[k*(a+c)/n for a,c in zip(x,y)]
                assert dot(edge,sub(x,y))==0
                assert dot(edge,sub(x,b))==k*(1-b[i]-b[j])/n
                assert (1-b[i]-b[j])**2<=2*dot(sub(x,b),sub(x,b))
                checks+=1
    return checks

assert (F(0)+F(0))/3-2*F(-1,3)/3==F(2,9)
count=0
for n in (3,5,11):
    k=F(7,8)
    points=[[F(i==j) for j in range(n)] for i in range(n)]
    count+=test(points,points+[[F(i-1,3) for i in range(n)]],k)
    for l in range(n):
        for i in range(n):
            for j in range(n):
                entry=k*F((i==l)+(j==l),n) if i!=j else F(0)
                transverse=F((i==l)+(j==l),n)-F(2,n*n)
                assert entry==k*transverse+2*k/n*(F(1,n)-(i==j==l))
print(count,"ordered report-edge checks and all transverse identities passed")
