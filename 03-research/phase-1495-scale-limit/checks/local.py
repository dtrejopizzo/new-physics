from fractions import Fraction as F
from itertools import product
from math import comb,prod
W=list(product(range(2),repeat=4))
R=range(5)
a=F(2,5)
def P(x,y):
    return prod(a*(s+i) if j else 1-a*(s+i)
                for s,i,j in zip((1,1,0,0),x,y))
rows=[[sum(P(x,y) for x in W if sum(x)==r)/comb(4,r) for y in W] for r in R]
def solve(M,b):
    M=[row+[t] for row,t in zip(M,b)]
    for i in R:
        M[i]=[x/M[i][i] for x in M[i]]
        for j in R:
            if i!=j:M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
    return [row[-1] for row in M]
A=[[sum(v for v,y in zip(row,W) if sum(y)==k) for k in R] for row in rows]
def thin(row,x):
    return [sum(row[j]*comb(j,k)*x**k*(1-x)**(j-k) for j in range(k,5)) for k in R]
x=F('.995992')
u=[F(1,50)]*5
u[3]+=F(9,10)
q=thin([sum(v*b for v,b in zip(c,u)) for c in zip(*A)],x)
pi=solve([list(c) for c in zip(*A)],q)
print(pi)
def pq(g):
    return (q[2]+2*g/25)/6,(q[2]-g/25)/6
p0,q0=pq(x*x)
p1,q1=pq(F(1))
d=2*(p1-p0)**2/(4*p0)+4*(q1-q0)**2/(4*q1)
assert F('.992')<=x*x<1 and min(pi)>0 and sum(pi)==1
assert [sum(v*b for v,b in zip(c,pi)) for c in zip(*A)]==q
ratio=(1-x*x)**2/F('.008')**2*(1-100000*d)
assert ratio>F('.989')
print('risk fraction lower millionths',int(ratio*10**6))
assert (1-x*x)**2/F('.008')**2*(1-4500000*d)>F('.5')
assert 100000*d<F('.011')
def variance(row,z):
    return F(625,2)*(thin(row,z)[2]+z*z/25)-z**4
M=[[F(comb(4,k))*F(j,4)**k*(1-F(j,4))**(4-k) for k in R] for j in R]
for row in A:
    co=solve(M,[variance(row,F('.995')+F(j,800)) for j in R])
    print('variance Bernstein upper',max(co))
    assert max(co)<=F(309,2)
assert variance(A[3],F(1))==F(309,2)
c=x*x/50
assert p0>c
d2=(p1-p0)**2*(1/(4*(p0+c))+1/(4*(p0-c)))+(q1-q0)**2/q1
assert (1-x*x)**2/F('.008')**2*(1-100000*d2)>F('.988')
assert ratio>F('.989288')
print('nonzero disk bound passed')
